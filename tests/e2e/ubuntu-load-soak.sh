#!/usr/bin/env bash
# Bounded load/soak mechanics on one disposable Ubuntu 24.04 host.
# This harness never certifies production: its result is explicitly unqualified.
set -euo pipefail

[[ "${WERFT_DISPOSABLE_VM:-}" == 1 && "$EUID" == 0 ]] || {
  echo 'Run as root on a disposable Ubuntu 24.04 VM with WERFT_DISPOSABLE_VM=1.' >&2
  exit 64
}
source /etc/os-release
[[ "${ID:-}" == ubuntu && "${VERSION_ID:-}" == 24.04 && "$(uname -m)" == x86_64 ]] || {
  echo 'Unsupported test host' >&2
  exit 65
}
[[ -d /run/systemd/system && -e /sys/fs/cgroup/cgroup.controllers ]] || {
  echo 'systemd / cgroup v2 required' >&2
  exit 65
}
[[ ! -e /etc/werftkern/setup.json ]] || {
  echo 'Existing cluster: refusing destructive reuse' >&2
  exit 65
}
command -v git >/dev/null || { echo 'git is required for candidate binding' >&2; exit 65; }
candidate_commit="${WERFT_CANDIDATE_COMMIT:-}"
[[ "$candidate_commit" =~ ^[0-9a-f]{40}$ ]] || {
  echo 'WERFT_CANDIDATE_COMMIT must be a full source SHA' >&2
  exit 66
}
checkout_commit="$(git -c safe.directory="$PWD" rev-parse HEAD 2>/dev/null || true)"
[[ "$checkout_commit" == "$candidate_commit" ]] || {
  echo 'Source checkout does not match WERFT_CANDIDATE_COMMIT' >&2
  exit 66
}
candidate_run_id="${WERFT_CANDIDATE_RUN_ID:-}"
candidate_workflow="${WERFT_CANDIDATE_WORKFLOW:-}"
package_arg="${1:?Path to .deb required}"
[[ ! -L "$package_arg" ]] || { echo 'Package path must not be a symlink' >&2; exit 66; }
package="$(realpath "$package_arg")"
[[ -f "$package" ]] || { echo 'Package path is not a regular file' >&2; exit 66; }
package_sha256="$(sha256sum "$package" | awk '{print $1}')"
package_name="$(basename "$package")"
metadata_dir="$(mktemp -d /var/tmp/werftkern-load-package-metadata.XXXXXX)"
cleanup_metadata() { rm -rf -- "$metadata_dir"; }
trap cleanup_metadata EXIT
dpkg-deb --extract "$package" "$metadata_dir"
build_info="$metadata_dir/usr/share/werftkern/BUILD-INFO.json"
[[ -f "$build_info" && ! -L "$build_info" ]] || {
  echo 'Package BUILD-INFO.json is missing' >&2
  exit 66
}
python3 - "$build_info" "$candidate_commit" <<'PY'
import json
import pathlib
import sys

info = json.loads(pathlib.Path(sys.argv[1]).read_text())
if info.get("commit") != sys.argv[2]:
    raise SystemExit("Package BUILD-INFO commit does not match candidate SHA")
if info.get("qualified") is not False or info.get("signed") is not False:
    raise SystemExit("Only unsigned, explicitly unqualified lab packages are accepted")
PY
rm -rf -- "$metadata_dir"
trap - EXIT

duration="${WERFT_LOAD_SOAK_SECONDS:-60}"
interval="${WERFT_LOAD_SOAK_INTERVAL:-1}"
max_rss_growth="${WERFT_MAX_RSS_GROWTH_KIB:-16384}"
expected_runtime_version="${WERFT_EXPECTED_RUNTIME_VERSION:-0.2.0-dev.4}"
[[ "$duration" =~ ^[1-9][0-9]*$ && "$duration" -le 300 ]] || {
  echo 'WERFT_LOAD_SOAK_SECONDS must be an integer from 1 to 300' >&2
  exit 66
}
[[ "$interval" =~ ^[1-9][0-9]*$ && "$interval" -le 10 ]] || {
  echo 'WERFT_LOAD_SOAK_INTERVAL must be an integer from 1 to 10' >&2
  exit 66
}
[[ "$max_rss_growth" =~ ^[0-9]+$ && "$max_rss_growth" -le 131072 ]] || {
  echo 'WERFT_MAX_RSS_GROWTH_KIB must be an integer from 0 to 131072' >&2
  exit 66
}
[[ "$expected_runtime_version" =~ ^[0-9]+\.[0-9]+\.[0-9]+-[a-z0-9][a-z0-9.+-]*$ ]] || {
  echo 'WERFT_EXPECTED_RUNTIME_VERSION must be a release version' >&2
  exit 66
}

out="${WERFT_EVIDENCE_DIR:-/var/tmp/werftkern-load-soak}"
private="$(mktemp -d /root/werftkern-load-private.XXXXXX)"
chmod 0700 "$private"
mkdir -p "$out"
chmod 0700 "$out"
start="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
start_epoch="$(date +%s)"
stage=installation
samples=0
ready_samples=0
health_failures=0
request_count=0
request_failures=0
initial_rss=0
final_rss=0
peak_rss=0
peak_cpu=0
journal_capture="not-run"
journal_lines=0
journal_error_lines=0
journal_known_transient=0
journal_known_informational=0
journal_unexpected_error_lines=0
journal_leak_markers=0
journal_review_by_unit="{}"
journal_redacted_errors_by_unit="{}"
dashboard_pid=""
result() {
  code=$?
  if [[ -n "${dashboard_pid:-}" ]]; then
    kill "$dashboard_pid" 2>/dev/null || true
    wait "$dashboard_pid" 2>/dev/null || true
  fi
  STATUS_CODE="$code" TEST_STAGE="$stage" python3 - "$out/load-soak-result.json" "$candidate_commit" "$checkout_commit" "$candidate_run_id" "$candidate_workflow" "$package_name" "$package_sha256" "$duration" "$interval" "$max_rss_growth" "$samples" "$ready_samples" "$health_failures" "$request_count" "$request_failures" "$initial_rss" "$final_rss" "$peak_rss" "$peak_cpu" "$start" "$journal_capture" "$journal_lines" "$journal_error_lines" "$journal_known_transient" "$journal_known_informational" "$journal_unexpected_error_lines" "$journal_leak_markers" "$journal_review_by_unit" "$journal_redacted_errors_by_unit" <<'PY'
import datetime
import json
import pathlib
import sys

(
    output, candidate_commit, checkout_commit, run_id, workflow, package_name,
    package_sha, duration, interval, max_growth, samples, ready_samples,
    health_failures, request_count, request_failures, initial_rss, final_rss,
    peak_rss, peak_cpu, started, journal_capture, journal_lines,
    journal_error_lines, journal_known_transient, journal_known_informational, journal_unexpected_error_lines,
    journal_leak_markers, journal_review_by_unit, journal_redacted_errors_by_unit,
) = sys.argv[1:]
status_code = int(__import__("os").environ["STATUS_CODE"])
rss_growth = max(0, int(final_rss) - int(initial_rss))
result = {
    "suite": "real-ubuntu-single-host-load-soak",
    "stage": __import__("os").environ["TEST_STAGE"],
    "startedAt": started,
    "finishedAt": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "exitCode": status_code,
    "status": "passed" if status_code == 0 else "failed",
    "durationSeconds": int(duration),
    "intervalSeconds": int(interval),
    "samples": int(samples),
    "readySamples": int(ready_samples),
    "healthFailures": int(health_failures),
    "requests": int(request_count),
    "requestFailures": int(request_failures),
    "resource": {
        "initialRssKiB": int(initial_rss),
        "finalRssKiB": int(final_rss),
        "peakRssKiB": int(peak_rss),
        "rssGrowthKiB": rss_growth,
        "maxAllowedRssGrowthKiB": int(max_growth),
        "peakServiceCpuPercent": float(peak_cpu),
        "leakCheck": "passed" if status_code == 0 and rss_growth <= int(max_growth) else "failed",
    },
    "errorLogReview": {
        "capture": journal_capture,
        "journalLines": int(journal_lines),
        "errorLines": int(journal_error_lines),
        "knownTransientMarkers": int(journal_known_transient),
        "knownInformationalMarkers": int(journal_known_informational),
        "unexpectedErrorLines": int(journal_unexpected_error_lines),
        "leakMarkers": int(journal_leak_markers),
        "byUnit": json.loads(journal_review_by_unit),
        "redactedErrorMessagesByUnit": json.loads(journal_redacted_errors_by_unit),
        "allowlistedTransient": "heartbeat_failed; keeping last durable desired state",
        "allowlistedInformational": "failed to detect default host (address family not supported by protocol)",
        "review": "passed" if (
            status_code == 0
            and journal_capture == "passed"
            and int(journal_unexpected_error_lines) == 0
            and int(journal_leak_markers) == 0
        ) else "failed",
    },
    "candidate": {
        "sourceCommit": candidate_commit,
        "checkoutCommit": checkout_commit,
        "workflowRunId": run_id,
        "workflow": workflow,
        "packageName": package_name,
        "packageSha256": package_sha,
    },
    "productionReady": False,
    "qualification": "unqualified-lab-mechanics-only; not production evidence",
    "limits": {
        "oneHost": True,
        "boundedDuration": True,
        "maxDurationSeconds": 300,
        "maxWorkloadReplicas": 2,
    },
}
pathlib.Path(output).write_text(json.dumps(result, indent=2) + "\n")
PY
  if [[ "$code" != 0 ]]; then
    printf 'FAILED at stage %s: leave disposable VM for inspection. No automatic wipe of keys/data.\n' "$stage" >&2
  fi
  rm -rf -- "$private"
  exit "$code"
}
trap result EXIT

apt-get update
DEBIAN_FRONTEND=noninteractive apt-get install -y python3 curl "$package"
address="${WERFT_NODE_ADDRESS:-127.0.0.1}"
werft setup --name load-soak --address "$address"
werft version > "$out/version.txt"
docker version > "$out/docker-version.txt"
etcd --version > "$out/etcd-version.txt"

stage=warmup
werft demo --replicas 2 --wait
cluster="$(werft status --json | python3 -c 'import json,sys;print(json.load(sys.stdin)["clusterId"])')"
filter="org.werftkern.runtime.cluster=$cluster"
werft status --json > "$private/status-warmup.json"
werft health --all --json --expected-version "$expected_runtime_version" > "$private/health-warmup.json"

sample_resources() {
  local total_cpu=0
  local total_rss=0
  local service pid cpu rss
  for service in werftkern-control.service werftkern-agent.service werftkern-etcd.service; do
    pid="$(systemctl show -p MainPID --value "$service" 2>/dev/null || true)"
    if [[ "$pid" =~ ^[1-9][0-9]*$ ]]; then
      read -r cpu rss < <(ps -p "$pid" -o %cpu=,rss= | awk 'NF {printf "%.2f %d\n", $1+0, $2+0}')
      cpu="${cpu:-0}"
      rss="${rss:-0}"
    else
      cpu=0
      rss=0
    fi
    total_cpu="$(awk -v a="$total_cpu" -v b="$cpu" 'BEGIN { printf "%.2f", a+b }')"
    total_rss=$((total_rss + rss))
  done
  printf '%s %s\n' "$total_cpu" "$total_rss"
}

read -r first_cpu initial_rss < <(sample_resources)
final_rss="$initial_rss"
peak_rss="$initial_rss"
peak_cpu="$first_cpu"
deadline=$(($(date +%s) + duration))
stage=soak
while (( $(date +%s) < deadline )); do
  samples=$((samples + 1))
  ready=false
  if werft status --json > "$private/status-$samples.json" 2> "$private/status-$samples.err"; then
    if python3 - "$private/status-$samples.json" <<'PY'
import json
import sys
state = json.loads(open(sys.argv[1]).read())
workload = state["workloads"]["demo"]
assert workload["phase"] == "ready"
assert workload["spec"]["replicas"] == 2
allocations = [a for a in state["allocations"].values() if a["desired"] == "run"]
assert len(allocations) == 2 and all(a["phase"] == "ready" for a in allocations)
PY
    then
      ready=true
      ready_samples=$((ready_samples + 1))
    fi
  fi
  if ! werft health --all --json --expected-version "$expected_runtime_version" > "$private/health-$samples.json" 2> "$private/health-$samples.err"; then
    health_failures=$((health_failures + 1))
  fi
  mapfile -t endpoints < <(werft endpoints demo 2> "$private/endpoints-$samples.err" || true)
  if [[ "${#endpoints[@]}" -ne 2 ]]; then
    request_failures=$((request_failures + 1))
  else
    for endpoint in "${endpoints[@]}"; do
      request_count=$((request_count + 1))
      if ! curl --fail --silent --show-error --noproxy '*' --max-time 5 "$endpoint/healthz" > /dev/null; then
        request_failures=$((request_failures + 1))
      fi
    done
  fi
  read -r cpu rss < <(sample_resources)
  final_rss="$rss"
  (( rss > peak_rss )) && peak_rss="$rss"
  awk -v current="$cpu" -v peak="$peak_cpu" 'BEGIN { exit !(current > peak) }' && peak_cpu="$cpu" || true
  printf '%s\n' "{\"sample\":$samples,\"ready\":$ready,\"cpuPercent\":$cpu,\"rssKiB\":$rss}" >> "$out/load-soak-samples.ndjson"
  sleep "$interval"
done

stage=qualification
min_samples=5
rss_growth=$((final_rss - initial_rss))
if (( samples < min_samples || ready_samples != samples || health_failures != 0 || request_failures != 0 || rss_growth > max_rss_growth )); then
  echo "bounded load/soak qualification failed: samples=$samples ready=$ready_samples healthFailures=$health_failures requestFailures=$request_failures rssGrowthKiB=$rss_growth" >&2
  exit 1
fi
stage=cleanup
werft delete demo
for _ in $(seq 1 120); do
  if werft status --json | python3 -c 'import json,sys;s=json.load(sys.stdin);sys.exit(0 if "demo" not in s["workloads"] and not s["allocations"] else 1)'; then
    break
  fi
  sleep 1
done
werft doctor > "$out/doctor.txt"
stage=journal-review
journal_file="$private/journal.log"
if journalctl --no-pager --quiet --output=json   --since "@$start_epoch"   -u werftkern-control.service   -u werftkern-agent.service   -u werftkern-etcd.service > "$journal_file" 2> "$private/journal.err"; then
  journal_capture="passed"
else
  journal_capture="failed"
fi
if [[ "$journal_capture" == "passed" ]]; then
  read -r journal_lines journal_error_lines journal_known_transient journal_known_informational journal_unexpected_error_lines journal_leak_markers journal_review_by_unit journal_redacted_errors_by_unit < <(
    python3 - "$journal_file" <<'PY'
import json
import pathlib
import re
import sys

lines = pathlib.Path(sys.argv[1]).read_text(errors="replace").splitlines()
error_pattern = re.compile(r"\b(error|failed|fatal|panic|oom|out of memory|segfault|leak)\b", re.IGNORECASE)
leak_pattern = re.compile(r"\b(leak|oom|out of memory|segfault)\b", re.IGNORECASE)
known_pattern = re.compile(r"heartbeat_failed; keeping last durable desired state", re.IGNORECASE)
informational_pattern = re.compile(r"^failed to detect default host \(address family not supported by protocol\)$", re.IGNORECASE)
unit_review = {}
redacted_errors_by_unit = {}
journal_lines = 0
error_lines = 0
known_transient = 0
known_informational = 0
leak_markers = 0

def redact_message(message):
    value = re.sub(r"(?i)\b(token|secret|password|authorization|cookie|key)\s*[:=]\s*[^ ]+", r"\1=<redacted>", message)
    value = re.sub(r"\b\d{4}-\d{2}-\d{2}T[^ ]+", "<timestamp>", value)
    value = re.sub(r"\b(?:[0-9a-f]{16,})\b", "<hex>", value, flags=re.IGNORECASE)
    value = re.sub(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", "<ip>", value)
    value = re.sub(r"/(?:[^ ]+)+", "<path>", value)
    value = re.sub(r"\b\d+\b", "<num>", value)
    return " ".join(value.split())[:180]

for raw in lines:
    try:
        entry = json.loads(raw)
    except json.JSONDecodeError:
        continue
    journal_lines += 1
    message = str(entry.get("MESSAGE", ""))
    unit = str(entry.get("_SYSTEMD_UNIT", "unknown"))
    counts = unit_review.setdefault(unit, {"journalLines": 0, "errorLines": 0, "knownTransientMarkers": 0, "knownInformationalMarkers": 0, "leakMarkers": 0})
    counts["journalLines"] += 1
    is_error = bool(error_pattern.search(message))
    is_known = bool(known_pattern.search(message))
    is_informational = bool(informational_pattern.search(message))
    is_leak = bool(leak_pattern.search(message))
    error_lines += int(is_error)
    known_transient += int(is_known)
    known_informational += int(is_informational)
    leak_markers += int(is_leak)
    counts["errorLines"] += int(is_error)
    counts["knownTransientMarkers"] += int(is_known)
    counts["knownInformationalMarkers"] += int(is_informational)
    counts["leakMarkers"] += int(is_leak)
    if is_error:
        bucket = redacted_errors_by_unit.setdefault(unit, [])
        redacted = redact_message(message)
        if redacted and redacted not in bucket and len(bucket) < 5:
            bucket.append(redacted)
print(
    journal_lines,
    error_lines,
    known_transient,
    known_informational,
    max(0, error_lines - known_transient - known_informational),
    leak_markers,
    json.dumps(unit_review, sort_keys=True, separators=(",", ":")),
    json.dumps(redacted_errors_by_unit, sort_keys=True, separators=(",", ":")),
)
PY
  )
else
  journal_lines=0
  journal_error_lines=1
  journal_known_transient=0
  journal_known_informational=0
  journal_unexpected_error_lines=1
  journal_leak_markers=1
  journal_review_by_unit="{}"
  journal_redacted_errors_by_unit="{}"
fi
if [[ "$journal_capture" != "passed" || "$journal_unexpected_error_lines" != 0 || "$journal_leak_markers" != 0 ]]; then
  echo "error-log/leak review failed: capture=$journal_capture lines=$journal_lines errors=$journal_error_lines knownTransient=$journal_known_transient unexpected=$journal_unexpected_error_lines leakMarkers=$journal_leak_markers" >&2
  exit 1
fi
stage=complete
printf 'REAL UBUNTU LOAD/SOAK PASSED. Evidence: %s\n' "$out"
