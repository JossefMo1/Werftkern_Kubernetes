#!/usr/bin/env bash
# Destructive only on a fresh disposable Ubuntu 24.04 runner.
# This validates mechanics with explicitly unsigned/unqualified lab packages.
set -euo pipefail

[[ "${WERFT_DISPOSABLE_VM:-}" == 1 && "$EUID" == 0 ]] || {
  echo "Run as root on a disposable Ubuntu 24.04 VM with WERFT_DISPOSABLE_VM=1." >&2
  exit 64
}
source /etc/os-release
[[ "$ID" == ubuntu && "$VERSION_ID" == 24.04 && "$(uname -m)" == x86_64 ]] || {
  echo "Unsupported test host" >&2
  exit 65
}
[[ -d /run/systemd/system && -e /sys/fs/cgroup/cgroup.controllers ]] || {
  echo "systemd / cgroup v2 required" >&2
  exit 65
}
[[ ! -e /etc/werftkern/setup.json ]] || {
  echo "Existing cluster: refusing destructive reuse" >&2
  exit 65
}
command -v git >/dev/null
command -v dpkg-deb >/dev/null
command -v openssl >/dev/null
candidate_commit="${WERFT_CANDIDATE_COMMIT:-}"
[[ "$candidate_commit" =~ ^[0-9a-f]{40}$ ]] || {
  echo "WERFT_CANDIDATE_COMMIT must be a full source SHA" >&2
  exit 66
}
checkout_commit="$(git -c safe.directory="$PWD" rev-parse HEAD)"
[[ "$checkout_commit" == "$candidate_commit" ]] || {
  echo "Source checkout does not match WERFT_CANDIDATE_COMMIT" >&2
  exit 66
}
candidate_run_id="${WERFT_CANDIDATE_RUN_ID:-}"
candidate_workflow="${WERFT_CANDIDATE_WORKFLOW:-}"
baseline_arg="${1:?Path to baseline .deb required}"
target_arg="${2:?Path to target .deb required}"
for package in "$baseline_arg" "$target_arg"; do
  [[ ! -L "$package" && -f "$package" ]] || {
    echo "Package must be a regular file" >&2
    exit 66
  }
done
target_release_version="${WERFT_TARGET_RELEASE_VERSION:-0.2.0-dev.4}"
target_package_version="${WERFT_TARGET_PACKAGE_VERSION:-0.2.0~dev4}"
[[ "$target_release_version" =~ ^[0-9]+\.[0-9]+\.[0-9]+-[a-z0-9][a-z0-9.+-]*$ ]] || {
  echo "WERFT_TARGET_RELEASE_VERSION must be a release version" >&2
  exit 66
}
[[ "$target_package_version" =~ ^[0-9]+\.[0-9]+\.[0-9]+~[a-z0-9][a-z0-9.+~-]*$ ]] || {
  echo "WERFT_TARGET_PACKAGE_VERSION must be a Debian package version" >&2
  exit 66
}
out="${WERFT_EVIDENCE_DIR:-/var/tmp/werftkern-upgrade-rollback}"
private="$(mktemp -d /root/werftkern-upgrade-rollback-private.XXXXXX)"
chmod 0700 "$private"
mkdir -p "$out"
chmod 0700 "$out"
stage=preflight
journal_path=""
operation=""
baseline_sha256="$(sha256sum "$baseline_arg" | awk '{print $1}')"
target_sha256="$(sha256sum "$target_arg" | awk '{print $1}')"
export CANDIDATE_COMMIT="$candidate_commit" CHECKOUT_COMMIT="$checkout_commit"
export CANDIDATE_RUN_ID="$candidate_run_id" CANDIDATE_WORKFLOW="$candidate_workflow"
export BASELINE_SHA256="$baseline_sha256" TARGET_SHA256="$target_sha256"
export JOURNAL_PATH="" OPERATION="" FORWARD_PHASE="" ROLLBACK_PHASE=""
export BASELINE_VERSION="" TARGET_VERSION=""
export STATE_SCHEMA_BEFORE="" STATE_SCHEMA_AFTER_UPGRADE="" STATE_SCHEMA_AFTER_ROLLBACK=""
export MIGRATION_STATUS="" DOWNGRADE_BOUNDARY="" API_COMPATIBILITY=""

result() {
  code=$?
  set +e
  EXIT_CODE="$code" TEST_STAGE="$stage" python3 - "$out/upgrade-rollback-result.json" <<'PY'
import datetime
import json
import os
import pathlib
import sys

path = pathlib.Path(sys.argv[1])
journal = pathlib.Path(os.environ.get("JOURNAL_PATH", ""))
record = {
    "suite": "real-ubuntu-single-host-upgrade-rollback",
    "status": "passed" if os.environ.get("EXIT_CODE") == "0" else "failed",
    "stage": os.environ.get("TEST_STAGE", ""),
    "startedAt": os.environ.get("TEST_START", ""),
    "finishedAt": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "candidate": {
        "sourceCommit": os.environ.get("CANDIDATE_COMMIT", ""),
        "checkoutCommit": os.environ.get("CHECKOUT_COMMIT", ""),
        "workflowRunId": os.environ.get("CANDIDATE_RUN_ID", ""),
        "workflow": os.environ.get("CANDIDATE_WORKFLOW", ""),
    },
    "packages": {
        "baselineSha256": os.environ.get("BASELINE_SHA256", ""),
        "targetSha256": os.environ.get("TARGET_SHA256", ""),
        "baselineVersion": os.environ.get("BASELINE_VERSION", ""),
        "targetVersion": os.environ.get("TARGET_VERSION", ""),
    },
    "operation": {
        "id": os.environ.get("OPERATION", ""),
        "forwardPhase": os.environ.get("FORWARD_PHASE", ""),
        "rollbackPhase": os.environ.get("ROLLBACK_PHASE", ""),
    },
    "qualification": "unqualified-lab-mechanics-only; not production evidence",
    "productionReady": False,
    "compatibility": {
        "apiVersion": "werftkern/v1alpha1",
        "stateSchemaBefore": int(os.environ.get("STATE_SCHEMA_BEFORE") or "0"),
        "stateSchemaAfterUpgrade": int(os.environ.get("STATE_SCHEMA_AFTER_UPGRADE") or "0"),
        "stateSchemaAfterRollback": int(os.environ.get("STATE_SCHEMA_AFTER_ROLLBACK") or "0"),
        "migration": os.environ.get("MIGRATION_STATUS", ""),
        "downgradeBoundary": os.environ.get("DOWNGRADE_BOUNDARY", ""),
        "apiHealth": os.environ.get("API_COMPATIBILITY", ""),
    },
}
if journal.is_file():
    try:
        value = json.loads(journal.read_text())
        record["journalReceipt"] = {
            "phase": value.get("phase"),
            "from": value.get("from"),
            "targetPackageVersion": (value.get("target") or {}).get("packageVersion"),
            "recoveryTargetPackageVersion": (value.get("recoveryTarget") or {}).get("packageVersion"),
        }
    except (OSError, ValueError):
        record["journalReceipt"] = {"phase": "unreadable"}
path.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
PY
  rm -rf "$private"
  if [[ "$code" != 0 ]]; then
    echo "FAILED at stage $stage; no production gate is closed." >&2
  fi
  exit "$code"
}
trap result EXIT
export TEST_START="$(date -u +%Y-%m-%dT%H:%M:%SZ)"

validate_package() {
  package="$1"
  expected_release="$2"
  expected_package="$3"
  metadata="$(mktemp -d "$private/metadata.XXXXXX")"
  dpkg-deb --extract "$package" "$metadata"
  python3 - "$metadata/usr/share/werftkern/BUILD-INFO.json" "$candidate_commit" "$expected_release" "$expected_package" <<'PY'
import json
import pathlib
import sys
info = json.loads(pathlib.Path(sys.argv[1]).read_text())
assert info["commit"] == sys.argv[2]
assert info["version"] == sys.argv[3]
assert info["packageVersion"] == sys.argv[4]
assert info["qualified"] is False and info["signed"] is False
assert info["target"] == "linux/amd64"
PY
  rm -rf "$metadata"
}
validate_package "$baseline_arg" "0.2.0-dev.3" "0.2.0~dev3"
validate_package "$target_arg" "$target_release_version" "$target_package_version"

make_envelope() {
  package="$1"
  release_version="$2"
  package_version="$3"
  source_version="$4"
  prefix="$5"
  package_sha="$(sha256sum "$package" | awk '{print $1}')"
  python3 - "$package_sha" "$release_version" "$package_version" "$source_version" <<'PY' > "$prefix.manifest"
import json
import sys
sha, version, package_version, source = sys.argv[1:]
print(json.dumps({
    "format": "werftkern-release/v1",
    "version": version,
    "packageVersion": package_version,
    "packageSha256": sha,
    "stateSchema": 2,
    "architecture": "amd64",
    "sources": [source],
}, sort_keys=True, separators=(",", ":")))
PY
  openssl genpkey -algorithm ED25519 -out "$prefix.key" >/dev/null 2>&1
  openssl pkey -in "$prefix.key" -pubout -out "$prefix.pub" >/dev/null 2>&1
  openssl pkeyutl -sign -rawin -inkey "$prefix.key" -in "$prefix.manifest" -out "$prefix.sig" >/dev/null 2>&1
  chmod 0600 "$prefix.key" "$prefix.sig" "$prefix.manifest"
  chmod 0644 "$prefix.pub"
}

stage=installation
apt-get update
DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends "$baseline_arg"
baseline_version="$(werft version | head -n 1)"
[[ "$baseline_version" == "Werftkern 0.2.0-dev.3" ]]
export BASELINE_VERSION="$baseline_version"
werft setup --name upgrade-rollback --address 127.0.0.1
stage=workload
werft demo --replicas 2 --wait
assert_schema() {
  label="$1"
  status_file="$private/status-$label.json"
  werft status --json > "$status_file"
  python3 - "$status_file" <<'PY'
import json
import sys
state = json.load(open(sys.argv[1]))
assert state["schema"] == 2
print(state["schema"])
PY
}
assert_health() {
  expected="$1"
  label="$2"
  health_file="$private/health-$label.json"
  werft health --all --json --expected-version "$expected" > "$health_file"
  python3 - "$health_file" "$expected" <<'PY'
import json
import sys
health = json.load(open(sys.argv[1]))
expected = sys.argv[2]
assert health["productionQualified"] is False
controllers = health["controllers"]
assert controllers
assert all(item["status"] == "ready" for item in controllers)
assert all(item["version"] == expected for item in controllers)
assert all(item["stateSchema"] == 2 for item in controllers)
print("passed")
PY
}

assert_ready() {
  expected="$1"
  status_file="$private/status.json"
  werft status --json > "$status_file"
  python3 - "$status_file" "$expected" <<'PY'
import json
import sys
state = json.load(open(sys.argv[1]))
expected = int(sys.argv[2])
workload = state["workloads"]["demo"]
allocations = [item for item in state["allocations"].values() if item["desired"] == "run"]
assert workload["phase"] == "ready"
assert workload["spec"]["replicas"] == expected
assert len(allocations) == expected
assert all(item["phase"] == "ready" for item in allocations)
PY
}
assert_ready 2
STATE_SCHEMA_BEFORE="$(assert_schema baseline)"
assert_health "0.2.0-dev.3" baseline
export STATE_SCHEMA_BEFORE API_COMPATIBILITY="passed" MIGRATION_STATUS="same-schema-v2-no-migration-required" DOWNGRADE_BOUNDARY="same-schema-explicit-only"

stage=forward-upgrade
make_envelope "$target_arg" "$target_release_version" "$target_package_version" "0.2.0~dev3" "$private/target"
target_json="$(werft-ops upgrade apply \
  --package "$target_arg" \
  --manifest "$private/target.manifest" \
  --signature "$private/target.sig" \
  --public-key "$private/target.pub" \
  --confirm-version "$target_release_version")"
printf '%s\n' "$target_json" > "$private/target-apply.json"
operation="$(python3 - "$private/target-apply.json" <<'PY'
import json, sys
value = json.load(open(sys.argv[1]))
assert value["phase"] == "awaiting-runtime-qualification"
print(value["id"])
PY
)"
export OPERATION="$operation"
journal_path="/var/lib/werftkern/updates/$target_sha256/journal.json"
export JOURNAL_PATH="$journal_path"
python3 - "$journal_path" <<'PY'
import json, sys
assert json.load(open(sys.argv[1]))["phase"] == "awaiting-runtime-qualification"
PY
werft-ops upgrade finish --journal "$journal_path" --confirm-operation "$operation" > "$private/target-finish.json"
python3 - "$private/target-finish.json" <<'PY'
import json, sys
assert json.load(open(sys.argv[1]))["phase"] == "completed-runtime-verified"
PY
target_version="$(werft version | head -n 1)"
[[ "$target_version" == "Werftkern $target_release_version" ]]
export TARGET_VERSION="$target_version"
assert_ready 2
STATE_SCHEMA_AFTER_UPGRADE="$(assert_schema upgraded)"
assert_health "$target_release_version" upgraded
export STATE_SCHEMA_AFTER_UPGRADE
systemctl is-active --quiet werftkern-control.service
systemctl is-active --quiet werftkern-agent.service
export FORWARD_PHASE="completed-runtime-verified"

stage=rollback
make_envelope "$baseline_arg" "0.2.0-dev.3" "0.2.0~dev3" "$target_package_version" "$private/baseline"
werft-ops upgrade rollback \
  --journal "$journal_path" \
  --package "$baseline_arg" \
  --manifest "$private/baseline.manifest" \
  --signature "$private/baseline.sig" \
  --public-key "$private/baseline.pub" \
  --confirm-operation "$operation" > "$private/rollback.json"
python3 - "$private/rollback.json" <<'PY'
import json, sys
assert json.load(open(sys.argv[1]))["phase"] == "awaiting-runtime-qualification"
PY
werft-ops upgrade finish --journal "$journal_path" --confirm-operation "$operation" > "$private/rollback-finish.json"
python3 - "$private/rollback-finish.json" <<'PY'
import json, sys
assert json.load(open(sys.argv[1]))["phase"] == "completed-runtime-verified"
PY
rollback_version="$(werft version | head -n 1)"
[[ "$rollback_version" == "Werftkern 0.2.0-dev.3" ]]
export ROLLBACK_PHASE="completed-runtime-verified"
assert_ready 2
STATE_SCHEMA_AFTER_ROLLBACK="$(assert_schema rolled-back)"
assert_health "0.2.0-dev.3" rolled-back
export STATE_SCHEMA_AFTER_ROLLBACK
systemctl is-active --quiet werftkern-control.service
systemctl is-active --quiet werftkern-agent.service
stage=complete
