#!/usr/bin/env bash
# DESTRUCTIVE ONLY WITH RESPECT TO THIS NEW TEST CLUSTER. Dedicated disposable VM.
# Not run in the authoring sandbox. A passing result requires real Docker + etcd.
set -euo pipefail
[[ "${WERFT_DISPOSABLE_VM:-}" == 1 && "$EUID" == 0 ]] || {
  echo 'Run as root on a disposable Ubuntu 24.04 VM with WERFT_DISPOSABLE_VM=1.' >&2; exit 64;
}
source /etc/os-release
[[ "$ID" == ubuntu && "$VERSION_ID" == 24.04 && "$(uname -m)" == x86_64 ]] || { echo 'Unsupported test host' >&2; exit 65; }
[[ -d /run/systemd/system && -e /sys/fs/cgroup/cgroup.controllers ]] || { echo 'systemd / cgroup v2 required' >&2; exit 65; }
[[ ! -e /etc/werftkern/setup.json ]] || { echo 'Existing cluster: refusing destructive reuse' >&2; exit 65; }
command -v dpkg-deb >/dev/null || { echo 'dpkg-deb is required' >&2; exit 65; }
command -v git >/dev/null || { echo 'git is required for candidate binding' >&2; exit 65; }
candidate_commit="${WERFT_CANDIDATE_COMMIT:-}"
[[ "$candidate_commit" =~ ^[0-9a-f]{40}$ ]] || { echo 'WERFT_CANDIDATE_COMMIT must be a full source SHA' >&2; exit 66; }
checkout_commit="$(git -c safe.directory="$PWD" rev-parse HEAD 2>/dev/null || true)"
[[ "$checkout_commit" == "$candidate_commit" ]] || { echo 'Source checkout does not match WERFT_CANDIDATE_COMMIT' >&2; exit 66; }
candidate_run_id="${WERFT_CANDIDATE_RUN_ID:-}"
candidate_workflow="${WERFT_CANDIDATE_WORKFLOW:-}"
package_arg="${1:?Path to .deb required}"
[[ ! -L "$package_arg" ]] || { echo 'Package path must not be a symlink' >&2; exit 66; }
package="$(realpath "$package_arg")"
[[ -f "$package" ]] || { echo 'Package path is not a regular file' >&2; exit 66; }
package_sha256="$(sha256sum "$package" | awk '{print $1}')"
package_name="$(basename "$package")"
metadata_dir="$(mktemp -d /var/tmp/werftkern-package-metadata.XXXXXX)"
dpkg-deb --extract "$package" "$metadata_dir"
build_info="$metadata_dir/usr/share/werftkern/BUILD-INFO.json"
[[ -f "$build_info" && ! -L "$build_info" ]] || { echo 'Package BUILD-INFO.json is missing' >&2; exit 66; }
python3 - "$build_info" "$candidate_commit" <<'PY'
import json, pathlib, sys

info = json.loads(pathlib.Path(sys.argv[1]).read_text())
if info.get("commit") != sys.argv[2]:
    raise SystemExit("Package BUILD-INFO commit does not match candidate SHA")
if info.get("qualified") is not False or info.get("signed") is not False:
    raise SystemExit("Only unsigned, explicitly unqualified lab packages are accepted")
PY
out="${WERFT_EVIDENCE_DIR:-/var/tmp/werftkern-e2e}"
mkdir -p "$out"; chmod 0700 "$out"
start="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
export TEST_EVIDENCE_DIR="$out" TEST_START="$start"
export CANDIDATE_COMMIT="$candidate_commit" CANDIDATE_RUN_ID="$candidate_run_id"
export CANDIDATE_WORKFLOW="$candidate_workflow" CHECKOUT_COMMIT="$checkout_commit"
export PACKAGE_SHA256="$package_sha256" PACKAGE_NAME="$package_name"
stage=installation
dashboard_pid=""
result() {
  code=$?
  if [[ -n "${dashboard_pid:-}" ]]; then
    kill "$dashboard_pid" 2>/dev/null || true
    wait "$dashboard_pid" 2>/dev/null || true
  fi
  EXIT_CODE="$code" TEST_STAGE="$stage" python3 - <<'PY'
import datetime,json,os,pathlib
p=pathlib.Path(os.environ['TEST_EVIDENCE_DIR'])/'ubuntu-vm-result.json'
p.write_text(json.dumps({'suite':'real-ubuntu-docker-etcd-single-node-e2e','stage':os.environ['TEST_STAGE'],'startedAt':os.environ['TEST_START'],'finishedAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exitCode':int(os.environ['EXIT_CODE']),'status':'passed' if os.environ['EXIT_CODE']=='0' else 'failed','candidate':{'sourceCommit':os.environ.get('CANDIDATE_COMMIT',''),'checkoutCommit':os.environ.get('CHECKOUT_COMMIT',''),'workflowRunId':os.environ.get('CANDIDATE_RUN_ID',''),'workflow':os.environ.get('CANDIDATE_WORKFLOW',''),'packageName':os.environ.get('PACKAGE_NAME',''),'packageSha256':os.environ.get('PACKAGE_SHA256','')},'note':'This record is generated only on the machine actually executing the test. It does not certify HA or multi-node networking.'},indent=2)+'\n')
PY
  if [[ "$code" != 0 ]]; then
    printf 'FAILED at stage %s: leave the disposable VM for inspection. No automatic wipe of keys/data.\n' "$stage" >&2
  fi
  exit "$code"
}
trap result EXIT
apt-get update
# Ubuntu package sources must be configured by the operator. Do not add random repos.
DEBIAN_FRONTEND=noninteractive apt-get install -y python3 curl "$package"
address="${WERFT_NODE_ADDRESS:-127.0.0.1}"
werft setup --name runtime-e2e --address "$address"
werft version > "$out/version.txt"
docker version > "$out/docker-version.txt"
etcd --version > "$out/etcd-version.txt"
stage=demo
werft demo --replicas 2 --wait
assert_state() {
 local expected="$1"
 werft status --json | python3 -c '
import json,sys
s=json.load(sys.stdin); n=int(sys.argv[1]);w=s["workloads"]["demo"]
a=[a for a in s["allocations"].values() if a["desired"]=="run"]
assert w["phase"]=="ready" and w["spec"]["replicas"]==n
assert len(a)==n and all(x["phase"]=="ready" for x in a)
assert len({x["id"] for x in a})==n
' "$expected"
}
assert_state 2
cluster="$(werft status --json | python3 -c 'import sys,json;print(json.load(sys.stdin)["clusterId"])')"
filter="org.werftkern.runtime.cluster=$cluster"
probe() {
 while IFS= read -r endpoint; do curl --fail --silent --show-error --noproxy '*' "$endpoint/healthz" >/dev/null; done < <(werft endpoints demo)
}
probe
# Containers are real, constrained and running, not mocked agents.
docker ps -q --filter "label=$filter" | sort > "$out/container-ids-before.txt"
[[ "$(wc -l < "$out/container-ids-before.txt")" == 2 ]]
mapfile -t ids < "$out/container-ids-before.txt"
docker inspect "${ids[@]}" | python3 -c '
import json,sys
for c in json.load(sys.stdin):
 h=c["HostConfig"]
 assert c["State"]["Running"] and c["Config"]["User"]=="65532:65532"
 assert h["ReadonlyRootfs"] and not h["Privileged"] and "ALL" in h["CapDrop"]
 assert not h.get("Binds") and h["Memory"]==32*1024*1024
'
stage=service-restart
systemctl restart werftkern-control.service werftkern-agent.service
sleep 8
werft wait demo --timeout 120s
assert_state 2
probe
docker ps -q --filter "label=$filter" | sort > "$out/container-ids-after.txt"
cmp "$out/container-ids-before.txt" "$out/container-ids-after.txt"
stage=process-failure
docker ps -q --filter "label=$filter" | sort > "$out/container-ids-before-process-failure.txt"
victim="$(head -n 1 "$out/container-ids-before-process-failure.txt")"
[[ -n "$victim" ]]
docker kill "$victim" >/dev/null
werft wait demo --timeout 120s
assert_state 2
docker ps -q --filter "label=$filter" | sort > "$out/container-ids-after-process-failure.txt"
if cmp -s "$out/container-ids-before-process-failure.txt" "$out/container-ids-after-process-failure.txt"; then
 echo 'process failure did not produce a replacement container' >&2
 exit 1
fi
stage=docker-restart
systemctl restart docker.service
sleep 8
werft wait demo --timeout 120s
assert_state 2
probe
docker ps -q --filter "label=$filter" | sort > "$out/container-ids-after-docker-restart.txt"
cmp "$out/container-ids-before.txt" "$out/container-ids-after-docker-restart.txt"
stage=scale
werft scale demo 3
werft wait demo --timeout 120s
assert_state 3
probe
stage=rollback
werft rollback demo
werft wait demo --timeout 120s
assert_state 2
# The actual store must remain authoritative across its own restart.
stage=etcd-restart
systemctl restart werftkern-etcd.service
sleep 6
werft wait demo --timeout 120s
probe
# Test-only secret file and backup material stay OUTSIDE the uploaded evidence directory.
private="$(mktemp -d /root/clusterpilot-e2e-private.XXXXXX)"
chmod 0700 "$private"
stage=invalid-state-rejection
werft status --json > "$private/invalid-before-state.json"
python3 - "$private/invalid-before.json" "$private/invalid-before-state.json" <<'PY'
import json
import pathlib
import sys
state = json.loads(pathlib.Path(sys.argv[2]).read_text())
workload = state["workloads"]["demo"]
pathlib.Path(sys.argv[1]).write_text(json.dumps({
    "generation": workload["generation"],
    "phase": workload["phase"],
    "spec": workload["spec"],
}, sort_keys=True, separators=(",", ":")) + "\n")
PY
python3 - "$private/invalid-state.json" "$private/invalid-before.json" <<'PY'
import copy
import json
import pathlib
import sys
before = json.loads(pathlib.Path(sys.argv[2]).read_text())
spec = copy.deepcopy(before["spec"])
spec["image"] = "invalid-image-reference"
pathlib.Path(sys.argv[1]).write_text(json.dumps({
    "apiVersion": "werftkern/v1alpha1",
    "name": "demo",
    "expectedGeneration": before["generation"],
    "spec": spec,
}) + "\n")
PY
invalid_exit=0
werft apply "$private/invalid-state.json" > "$private/invalid-state.log" 2>&1 || invalid_exit=$?
[[ "$invalid_exit" -ne 0 ]]
grep -q -- "IMAGE_DIGEST_REQUIRED" "$private/invalid-state.log"
werft status --json > "$private/invalid-after-state.json"
python3 - "$private/invalid-after.json" "$private/invalid-after-state.json" <<'PY'
import json
import pathlib
import sys
state = json.loads(pathlib.Path(sys.argv[2]).read_text())
workload = state["workloads"]["demo"]
pathlib.Path(sys.argv[1]).write_text(json.dumps({
    "generation": workload["generation"],
    "phase": workload["phase"],
    "spec": workload["spec"],
}, sort_keys=True, separators=(",", ":")) + "\n")
PY
cmp "$private/invalid-before.json" "$private/invalid-after.json"
python3 - "$out/invalid-state-rejection.json" "$private/invalid-state.log" "$private/invalid-before.json" "$private/invalid-after.json" "$invalid_exit" <<'PY'
import json
import pathlib
import sys
output, log_path, before_path, after_path, exit_code = sys.argv[1:]
log = pathlib.Path(log_path).read_text(errors="replace")
assert "IMAGE_DIGEST_REQUIRED" in log
assert pathlib.Path(before_path).read_bytes() == pathlib.Path(after_path).read_bytes()
pathlib.Path(output).write_text(json.dumps({
    "suite": "real-ubuntu-single-host-invalid-state",
    "attempt": "apply-invalid-image-digest",
    "exitCode": int(exit_code),
    "errorCode": "IMAGE_DIGEST_REQUIRED",
    "stateUnchanged": True,
    "productionReady": False,
    "qualification": "unqualified-lab-mechanics-only; not production evidence",
}, indent=2) + "\n")
PY
stage=error-journal
journal_file="$private/invalid-state-journal.jsonl"
journal_capture=failed
if journalctl --no-pager --quiet --output=json --since "$start" -u werftkern-control.service -u werftkern-agent.service -u werftkern-etcd.service > "$journal_file" 2> "$private/invalid-state-journal.err"; then
  journal_capture=passed
fi
[[ "$journal_capture" == "passed" ]]
python3 - "$out/error-journal-review.json" "$journal_file" <<'PY'
import json
import pathlib
import re
import sys
output, journal_path = sys.argv[1:]
lines = pathlib.Path(journal_path).read_text(errors="replace").splitlines()
error_pattern = re.compile(r"\b(error|failed|fatal|panic|oom|out of memory|segfault|leak)\b", re.IGNORECASE)
leak_pattern = re.compile(r"\b(leak|oom|out of memory|segfault)\b", re.IGNORECASE)
known_transient = re.compile(r"heartbeat_failed; keeping last durable desired state", re.IGNORECASE)
known_informational = re.compile(r"^failed to detect default host \(address family not supported by protocol\)$", re.IGNORECASE)
known_expected = (
    re.compile(
        r"\[core\] grpc: addrConn\.createTransport failed to connect to .*"
        r"desc = \"transport: Error while dialing:? ?dial tcp .*: connect: connection refused\"",
        re.IGNORECASE,
    ),
    re.compile(
        r"^(?:stopping|stopped) secure grpc server due to error: accept tcp .*:"
        r" use of closed network connection$",
        re.IGNORECASE,
    ),
)

def redact_marker(message):
    marker = re.sub(
        r"(?i)\b(authorization|token|password|secret|credential)\b\s*[:=]\s*\S+",
        r"\1=<redacted>",
        message,
    )
    marker = re.sub(r"https?://\S+", "<url>", marker)
    marker = re.sub(r"/[^\s]+", "<path>", marker)
    marker = re.sub(r"\b[0-9a-f]{16,}\b", "<id>", marker, flags=re.IGNORECASE)
    marker = re.sub(r"\b\d+\b", "<n>", marker)
    marker = re.sub(r"\s+", " ", marker).strip()
    return marker[:500]

error_lines = 0
known_transient_count = 0
known_informational_count = 0
known_expected_count = 0
leak_markers = 0
journal_lines = 0
unexpected_markers = {}
for raw in lines:
    try:
        entry = json.loads(raw)
    except json.JSONDecodeError:
        continue
    journal_lines += 1
    message = str(entry.get("MESSAGE", ""))
    is_error = bool(error_pattern.search(message))
    error_lines += int(is_error)
    known_transient_count += int(bool(known_transient.search(message)))
    known_informational_count += int(bool(known_informational.search(message)))
    expected = any(pattern.search(message) for pattern in known_expected)
    known_expected_count += int(expected)
    leak_markers += int(bool(leak_pattern.search(message)))
    if (
        is_error
        and not known_transient.search(message)
        and not known_informational.search(message)
        and not expected
    ):
        marker = redact_marker(message)
        unexpected_markers[marker] = unexpected_markers.get(marker, 0) + 1
unexpected = sum(unexpected_markers.values())
review = "passed" if unexpected == 0 and leak_markers == 0 else "failed"
pathlib.Path(output).write_text(json.dumps({
    "suite": "real-ubuntu-single-host-error-journal",
    "capture": "passed",
    "journalLines": journal_lines,
    "errorLines": error_lines,
    "knownTransientMarkers": known_transient_count,
    "knownInformationalMarkers": known_informational_count,
    "knownExpectedMarkers": known_expected_count,
    "unexpectedErrorLines": unexpected,
    "unexpectedMarkers": [
        {"marker": marker, "count": count}
        for marker, count in sorted(unexpected_markers.items())
    ],
    "leakMarkers": leak_markers,
    "review": review,
    "productionReady": False,
    "qualification": "unqualified-lab-mechanics-only; not production evidence",
}, indent=2) + "\n")
assert review == "passed", f"unexpected journal markers: {unexpected_markers}"
PY
stage=dashboard
werft dashboard --listen 127.0.0.1:8787 > "$private/dashboard.log" 2>&1 &
dashboard_pid=$!
dashboard_code=""
for _ in $(seq 1 30); do
 dashboard_code="$(sed -nE 's/.*Anmeldecode .*: ([0-9a-f]+).*/\1/p' "$private/dashboard.log" | tail -1 || true)"
 [[ -n "$dashboard_code" ]] && break
 sleep 1
done
[[ -n "$dashboard_code" ]]
curl --fail --silent --show-error --noproxy '*' http://127.0.0.1:8787/ > "$out/dashboard.html"
grep -q -- 'LOKALER, GESCHÜTZTER ZUGANG' "$out/dashboard.html"
unauth_status="$(curl --silent --show-error --noproxy '*' -o "$private/unauthorized.response" -w '%{http_code}' http://127.0.0.1:8787/api/state)"
[[ "$unauth_status" == 401 ]]
grep -q -- 'LOGIN_REQUIRED' "$private/unauthorized.response"
login_status="$(curl --silent --show-error --noproxy '*' -o "$private/session.json" -w '%{http_code}' -X POST -H 'Content-Type: application/json' -H 'Origin: http://127.0.0.1:8787' --data "{\"code\":\"$dashboard_code\"}" http://127.0.0.1:8787/session)"
[[ "$login_status" == 200 ]]
dashboard_token="$(python3 - "$private/session.json" <<'PY'
import json,sys
token=json.loads(open(sys.argv[1]).read()).get("token","")
assert token
print(token)
PY
)"
curl --fail --silent --show-error --noproxy '*' -H "Authorization: Bearer $dashboard_token" http://127.0.0.1:8787/api/state > "$out/dashboard-state.json"
python3 - "$out/dashboard-state.json" <<'PY'
import json,sys
state=json.loads(open(sys.argv[1]).read())
assert "workloads" in state and "demo" in state["workloads"]
PY
wrong_host_status="$(curl --silent --show-error --noproxy '*' -o "$private/wrong-host.response" -w '%{http_code}' -H 'Host: attacker.invalid' http://127.0.0.1:8787/)"
[[ "$wrong_host_status" == 403 ]]
printf 'disposable-runtime-test-value' > "$private/fixture.secret"
chmod 0600 "$private/fixture.secret"
werft secret put e2e --file "$private/fixture.secret"
werft status --json | python3 -c '
import json,sys
w=json.load(sys.stdin)["workloads"]["demo"];w["spec"]["secrets"]=[{"name":"e2e","version":1}]
print(json.dumps({"apiVersion":"werftkern/v1alpha1","name":"demo","expectedGeneration":w["generation"],"spec":w["spec"]}))
' > "$private/deploy.json"
stage=secret-rollout
werft apply "$private/deploy.json"
werft wait demo --timeout 120s
stage=secret-container-count
mapfile -t secret_ids < <(docker ps -q --filter "label=$filter")
[[ "${#secret_ids[@]}" == 2 ]]
stage=secret-mount-verification
for id in "${secret_ids[@]}"; do
 docker inspect "$id" | python3 -c '
import json,sys
h=json.load(sys.stdin)[0]["HostConfig"]
assert h["RestartPolicy"]["Name"]=="no"
assert len(h["Binds"])==1 and h["Binds"][0].endswith(":/run/secrets:ro,rprivate")
'
 docker cp "$id:/run/secrets/e2e" "$private/copied.secret" >/dev/null
 cmp "$private/fixture.secret" "$private/copied.secret"
 rm "$private/copied.secret"
done
stage=encrypted-backup
werft backup create --out "$private/config.backup" --key-file "$private/backup.key"
werft backup inspect --file "$private/config.backup" --key-file "$private/backup.key" > /dev/null
(cd "$private" && sha256sum config.backup > "$out/config.backup.sha256")
python3 - "$out/config.backup.sha256" <<'PY'
import pathlib,re,sys
line=pathlib.Path(sys.argv[1]).read_text().strip()
assert re.fullmatch(r"[0-9a-f]{64}  config\.backup", line)
PY
# A logical backup must never be replayed into its source identity.  Exercise
# this negative authorization path on the live host and prove that the
# rejected restore did not mutate the running workload.
stage=backup-same-cluster-rejection
restore_before="$(werft status --json | python3 -c 'import json,sys;s=json.load(sys.stdin)["workloads"]["demo"];print("{}:{}:{}".format(s["generation"],s["phase"],s.get("paused", False)))')"
if werft backup restore --file "$private/config.backup" --key-file "$private/backup.key" --target-cluster "$cluster" > "$private/restore-same-cluster.log" 2>&1; then
 echo 'same-cluster restore unexpectedly succeeded' >&2
 exit 1
fi
grep -q -- 'RESTORE_REQUIRES_A_NEW_CLUSTER_IDENTITY' "$private/restore-same-cluster.log"
restore_after="$(werft status --json | python3 -c 'import json,sys;s=json.load(sys.stdin)["workloads"]["demo"];print("{}:{}:{}".format(s["generation"],s["phase"],s.get("paused", False)))')"
[[ "$restore_before" == "$restore_after" ]]
stage=positive-data-loss-and-restore
source_cluster="$cluster"
printf '%s\n' "$source_cluster" > "$out/restore-source-cluster-id.txt"
# Simulate loss of the original single-host identity and state. The disposable
# runner is the only target; preserve the source material below the private
# directory solely for inspection if the test fails. No source key/config is
# uploaded as evidence.
systemctl stop werftkern-agent.service werftkern-control.service werftkern-etcd.service
systemctl reset-failed werftkern-agent.service werftkern-control.service werftkern-etcd.service || true
# systemd normally reaps the etcd child with the unit.  Verify the listener is
# really gone before moving its state; a stale process would make the new
# identity appear to have an unavailable store.  The command-line match is
# limited to the Werftkern single-host port on this disposable VM.
for _ in $(seq 1 30); do
 if ! systemctl is-active --quiet werftkern-etcd.service; then break; fi
 sleep 1
done
for pid_path in /proc/[0-9]*; do
 pid="${pid_path##*/}"
 cmdline="$(tr '\0' ' ' < "$pid_path/cmdline" 2>/dev/null || true)"
 if [[ "$cmdline" == *"--listen-client-urls=https://127.0.0.1:23791"* ]]; then
  kill "$pid" 2>/dev/null || true
 fi
done
sleep 2
old_ids="$(docker ps -aq --filter "label=$filter")"
if [[ -n "$old_ids" ]]; then
 docker rm -f $old_ids >/dev/null
fi
mv /etc/werftkern "$private/source-etc"
mv /var/lib/werftkern "$private/source-var"
if ! werft setup --name restored-e2e --address "$address" > "$private/restore-setup.log" 2>&1; then
 # A node-readiness timeout must be diagnosable from the public evidence bundle.
 # Capture only service status/journals and a bounded Docker daemon summary; do
 # not upload private keys, setup.json, agent.json or backup material.
 journalctl -u werftkern-etcd.service -n 80 --no-pager > "$private/restore-etcd-journal.log" || true
 systemctl status werftkern-etcd.service --no-pager > "$private/restore-etcd-status.txt" || true
 journalctl -u werftkern-agent.service -n 120 --no-pager > "$private/restore-agent-journal.log" || true
 systemctl status werftkern-agent.service --no-pager > "$private/restore-agent-status.txt" || true
 journalctl -u werftkern-control.service -n 120 --no-pager > "$private/restore-control-journal.log" || true
 systemctl status werftkern-control.service --no-pager > "$private/restore-control-status.txt" || true
 docker info > "$private/restore-docker-info.txt" 2>&1 || true
 docker ps -a --no-trunc --format 'table {{.ID}}\\t{{.Image}}\\t{{.Status}}\\t{{.Names}}' > "$private/restore-docker-ps.txt" 2>&1 || true
 {
  echo 'setup-output:'
  tail -n 80 "$private/restore-setup.log"
  echo 'etcd-service-status:'
  cat "$private/restore-etcd-status.txt"
  echo 'etcd-journal:'
  cat "$private/restore-etcd-journal.log"
  echo 'agent-service-status:'
  cat "$private/restore-agent-status.txt"
  echo 'agent-journal:'
  cat "$private/restore-agent-journal.log"
  echo 'control-service-status:'
  cat "$private/restore-control-status.txt"
  echo 'control-journal:'
  cat "$private/restore-control-journal.log"
  echo 'docker-info:'
  cat "$private/restore-docker-info.txt"
  echo 'docker-ps:'
  cat "$private/restore-docker-ps.txt"
 } | sed -E 's#(/etc/werftkern|/var/lib/werftkern|/var/lib/docker|/root/clusterpilot-e2e-private\\.[^[:space:]]*)[^[:space:]]*#<redacted-path>#g' > "$out/restore-failure-diagnostics.txt" || true
 cat "$private/restore-setup.log" >&2
 cat "$private/restore-agent-status.txt" >&2 || true
 cat "$private/restore-control-status.txt" >&2 || true
 exit 1
fi
target_cluster="$(werft status --json | python3 -c 'import sys,json;print(json.load(sys.stdin)["clusterId"])')"
[[ -n "$target_cluster" && "$target_cluster" != "$source_cluster" ]]
printf '%s\n' "$target_cluster" > "$out/restore-target-cluster-id.txt"
filter="org.werftkern.runtime.cluster=$target_cluster"
werft status --json > "$out/restore-target-empty.json"
python3 - "$out/restore-target-empty.json" <<'PY'
import json,sys
state=json.load(open(sys.argv[1]))
assert state["clusterId"]
assert not state["workloads"] and not state["allocations"] and not state.get("secrets", {})
PY
werft backup restore --file "$private/config.backup" --key-file "$private/backup.key" --target-cluster "$target_cluster"
werft status --json > "$out/restore-status-paused.json"
python3 - "$out/restore-status-paused.json" "$target_cluster" <<'PY'
import json,sys
state=json.load(open(sys.argv[1]))
assert state["clusterId"] == sys.argv[2]
workload=state["workloads"]["demo"]
assert workload["paused"] is True and workload["phase"] == "paused"
assert workload["reason"] == "RESTORED_PAUSED_REVIEW_SOURCE_FENCING_AND_NODE_SELECTORS"
assert not state["allocations"]
PY
stage=positive-restore-resume
werft resume demo
werft wait demo --timeout 120s
assert_state 2
probe
werft status --json > "$out/restore-status-after-resume.json"
python3 - "$out/restore-status-after-resume.json" "$target_cluster" "$source_cluster" <<'PY'
import json,sys
state=json.load(open(sys.argv[1]))
assert state["clusterId"] == sys.argv[2] != sys.argv[3]
workload=state["workloads"]["demo"]
assert workload.get("paused", False) is False and workload["phase"] == "ready"
allocations=[a for a in state["allocations"].values() if a["desired"] == "run"]
assert len(allocations) == 2 and all(a["phase"] == "ready" for a in allocations)
PY
stage=dashboard-after-restore
# The first dashboard process was created before source identity loss. Its
# control-plane client may retain the old mTLS identity, so restart the local
# dashboard and authenticate again after the target identity is restored.
if [[ -n "${dashboard_pid:-}" ]]; then
  kill "$dashboard_pid" 2>/dev/null || true
  wait "$dashboard_pid" 2>/dev/null || true
  dashboard_pid=""
fi
after_dashboard_log="$private/dashboard-after-restore.log"
werft dashboard --listen 127.0.0.1:8788 > "$after_dashboard_log" 2>&1 &
dashboard_pid=$!
after_dashboard_code=""
for _ in $(seq 1 30); do
  after_dashboard_code="$(sed -nE 's/.*Anmeldecode .*: ([0-9a-f]+).*/\1/p' "$after_dashboard_log" | tail -1 || true)"
  [[ -n "$after_dashboard_code" ]] && break
  sleep 1
done
[[ -n "$after_dashboard_code" ]]
after_login_status="$(curl --silent --show-error --noproxy '*' -o "$private/after-session.json" -w '%{http_code}' -X POST -H 'Content-Type: application/json' -H 'Origin: http://127.0.0.1:8788' --data "{\"code\":\"$after_dashboard_code\"}" http://127.0.0.1:8788/session)"
[[ "$after_login_status" == 200 ]]
after_dashboard_token="$(python3 - "$private/after-session.json" <<'PY'
import json,sys
token=json.loads(open(sys.argv[1]).read()).get("token","")
assert token
print(token)
PY
)"
curl --fail --silent --show-error --noproxy '*' -H "Authorization: Bearer $after_dashboard_token" http://127.0.0.1:8788/api/state > "$out/dashboard-state-after-restore.json"
python3 - "$out/dashboard-state-after-restore.json" "$target_cluster" <<'PY'
import json,sys
state=json.load(open(sys.argv[1]))
assert state["clusterId"] == sys.argv[2]
workload=state["workloads"]["demo"]
assert workload["phase"] == "ready"
allocations=[a for a in state["allocations"].values() if a["desired"] == "run"]
assert len(allocations) == 2 and all(a["phase"] == "ready" for a in allocations)
PY
python3 - "$out/restore-source-cluster-id.txt" "$out/restore-target-cluster-id.txt" <<'PY'
import json,pathlib,sys
source=pathlib.Path(sys.argv[1]).read_text().strip()
target=pathlib.Path(sys.argv[2]).read_text().strip()
assert source and target and source != target
pathlib.Path(sys.argv[2].replace("restore-target-cluster-id.txt", "restore-new-identity.json")).write_text(json.dumps({"sourceClusterId":source,"targetClusterId":target,"restoredPaused":True,"resumedReady":True},indent=2)+"\n")
PY
stage=pause
werft pause demo
for _ in $(seq 1 120); do
 if [[ -z "$(docker ps -q --filter "label=$filter")" ]]; then break; fi
 sleep 1
done
[[ -z "$(docker ps -q --filter "label=$filter")" ]]
stage=resume
werft resume demo
werft wait demo --timeout 120s
probe

stage=delete
werft delete demo
for _ in $(seq 1 120); do
 if werft status --json | python3 -c 'import json,sys;s=json.load(sys.stdin);sys.exit(0 if "demo" not in s["workloads"] and not s["allocations"] else 1)'; then break; fi
 sleep 1
done
werft status --json | python3 -c 'import json,sys;s=json.load(sys.stdin);assert "demo" not in s["workloads"] and not s["allocations"]'
[[ -z "$(docker ps -aq --filter "label=$filter")" ]]
stage=doctor
werft doctor > "$out/doctor.txt"
rm -rf -- "$private"
stage=complete
printf 'REAL UBUNTU E2E PASSED. Evidence: %s\n' "$out"
