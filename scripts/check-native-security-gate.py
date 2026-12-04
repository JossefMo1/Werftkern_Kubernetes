#!/usr/bin/env python3
"""Fail-closed native security/dependency gate.

This is a release-quality regression contract, not a production approval. It
binds the checks to the exact source commit, executes the targeted negative
authorization/container-hardening tests, verifies Go module integrity, and
requires the pinned govulncheck report produced by CI. It intentionally keeps
productionReady false.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
from typing import Any

COMMIT_RE = re.compile(r"[0-9a-f]{40}\Z")

SOURCE_MARKERS: dict[str, tuple[str, ...]] = {
    "internal/control/api.go": (
        'if a.identity(r) != "admin"',
        '"ADMIN_IDENTITY_REQUIRED"',
        '"NODE_IDENTITY_REQUIRED"',
        '"ALLOCATION_SCOPE_DENIED"',
        '"DIRECT_BROWSER_ACCESS_DISABLED_USE_LOCAL_DASHBOARD"',
        'func authorizeHealthIdentity',
    ),
    "internal/dashboard/server.go": (
        "subtle.ConstantTimeCompare",
        "http.MaxBytesReader",
        '"LOGIN_REQUIRED"',
        '"ROUTE_NOT_ALLOWED"',
        '"Content-Security-Policy"',
    ),
    "internal/engine/docker.go": (
        '"ReadonlyRootfs": true',
        '"CapDrop": []string{"ALL"}',
        '"SecurityOpt": []string{"no-new-privileges:true"}',
        '"Privileged": false',
        '"PidsLimit": 256',
        # Keep the proxy exclusion tied to the constructor transport. A
        # readiness client may also use Proxy: nil, but that alone does not
        # protect privileged Docker API requests.
        "tr := &http.Transport{Proxy: nil, DialContext: func",
    ),
    # The control-plane TLS listener is a production trust boundary. Keep the
    # protocol floor, mandatory client verification and session-ticket policy
    # in the executable source contract so a permissive refactor cannot pass
    # the negative-authorization gate unnoticed.
    "internal/pki/pki.go": (
        "MinVersion: tls.VersionTLS13",
        "Proxy: nil, TLSClientConfig:",
        "ClientAuth: tls.RequireAndVerifyClientCert",
        "SessionTicketsDisabled: true",
    ),
}

ADMIN_ROUTE_MARKERS: tuple[str, ...] = (
    'm.HandleFunc("GET /v1/state", a.admin(',
    'm.HandleFunc("POST /v1/workloads", a.admin(',
    'm.HandleFunc("POST /v1/nodes", a.admin(',
    'm.HandleFunc("PUT /v1/secrets/{name}", a.admin(',
    'm.HandleFunc("POST /v1/maintenance", a.admin(',
    'm.HandleFunc("GET /v1/metrics", a.admin(',
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_findings(root: Path) -> list[str]:
    findings: list[str] = []
    for relative, markers in SOURCE_MARKERS.items():
        path = root / relative
        if not path.is_file():
            findings.append(f"SOURCE_MISSING:{relative}")
            continue
        text = path.read_text(encoding="utf-8")
        for marker in markers:
            if marker not in text:
                findings.append(f"SOURCE_MARKER_MISSING:{relative}:{marker}")
        if relative == "internal/control/api.go":
            for marker in ADMIN_ROUTE_MARKERS:
                if marker not in text:
                    findings.append(f"ADMIN_ROUTE_NOT_WRAPPED:{marker}")
            if 'm.HandleFunc("POST /v1/heartbeat", a.heartbeat)' not in text:
                findings.append("NODE_HEARTBEAT_ROUTE_MISSING")
    docker = root / "internal/engine/docker.go"
    if docker.is_file():
        docker_text = docker.read_text(encoding="utf-8")
        for pattern, reason in (
            (r'"Privileged"\s*:\s*true', "PRIVILEGED_CONTAINER_ENABLED"),
            (r'NetworkMode"\s*:\s*"host"', "HOST_NETWORK_ENABLED"),
        ):
            if re.search(pattern, docker_text):
                findings.append(reason)
    return findings


def evidence_ref(output: Path, root: Path) -> str:
    """Return a stable evidence reference for in-tree and explicit external paths."""
    try:
        return output.relative_to(root).as_posix()
    except ValueError:
        # --output intentionally accepts absolute paths for local diagnostics.
        # Preserve the caller-selected path instead of crashing the gate while
        # constructing its fail-closed report.
        return output.as_posix()


def run_command(command: list[str], output: Path, root: Path) -> dict[str, Any]:
    try:
        completed = subprocess.run(
            command,
            cwd=root,
            capture_output=True,
            text=True,
            timeout=600,
            check=False,
        )
        combined = completed.stdout + completed.stderr
        output.write_text(combined or "(no command output)\n", encoding="utf-8")
        return {
            "status": "passed" if completed.returncode == 0 else "failed",
            "exitCode": completed.returncode,
            "command": command,
            "evidence": evidence_ref(output, root),
            "evidenceSha256": sha256(output),
        }
    except (OSError, subprocess.SubprocessError) as error:
        output.write_text(f"{type(error).__name__}: command unavailable\n", encoding="utf-8")
        return {
            "status": "failed",
            "exitCode": None,
            "command": command,
            "evidence": evidence_ref(output, root),
            "evidenceSha256": sha256(output),
        }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--commit", required=True)
    parser.add_argument("--output", type=Path, default=Path("evidence/native-security-gate.json"))
    args = parser.parse_args()
    root = args.root.resolve()
    output = args.output if args.output.is_absolute() else root / args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    evidence_dir = output.parent

    blockers: list[str] = []
    if not COMMIT_RE.fullmatch(args.commit):
        blockers.append("SOURCE_COMMIT_INVALID")
    source_issues = source_findings(root)
    blockers.extend(source_issues)

    module_result = run_command(
        ["go", "mod", "verify"],
        evidence_dir / "go-mod-verify.txt",
        root,
    )
    auth_result = run_command(
        [
            "go",
            "test",
            "-race",
            "-count=1",
            "./internal/control",
            "./internal/dashboard",
            "./internal/engine",
        ],
        evidence_dir / "native-security-tests.txt",
        root,
    )
    vuln_report = root / "evidence" / "go-vulnerabilities.txt"
    vuln_result = {
        "status": "passed" if vuln_report.is_file() and vuln_report.stat().st_size > 0 else "failed",
        "evidence": "evidence/go-vulnerabilities.txt",
    }
    if vuln_result["status"] != "passed":
        blockers.append("GOVULNCHECK_EVIDENCE_MISSING")
    for result in (module_result, auth_result):
        if result["status"] != "passed":
            blockers.append("COMMAND_FAILED:" + result["command"][0])

    report = {
        "schema": "werftkern/native-security-gate/v1",
        "sourceCommit": args.commit,
        "productionReady": False,
        "qualification": "security-and-negative-authorization-contract-only; not production evidence",
        "status": "passed" if not blockers else "blocked",
        "checks": {
            "sourcePolicy": {
                "status": "passed" if not source_issues else "failed",
                "markerSet": "control-admin-node-gateway-dashboard-docker-hardening",
            },
            "goModVerify": module_result,
            "negativeAuthorizationAndHardeningTests": auth_result,
            "govulncheck": vuln_result,
        },
        "blockers": blockers,
        "notice": (
            "This report does not qualify a release. A protected workflow must bind "
            "it to the immutable RC, independently review findings, and retain "
            "productionReady=false until every release gate passes."
        ),
    }
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0 if not blockers else 1


if __name__ == "__main__":
    raise SystemExit(main())
