#!/usr/bin/env python3
"""Fail-closed consistency check for the first Native release scope.

This checker validates only the digest/identity shape of a Native single-host
qualification manifest. It does not authenticate evidence producers, replace
protected approvals, or grant production readiness. The former full-masterplan
manifest remains available to ``check-production-scope.py`` as a future
qualification contract and is deliberately not evaluated here.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
from pathlib import Path
import re


REQUIRED = (
    "unit-race",
    "static-analysis",
    "source-audit",
    "supported-toolchain-security",
    "ubuntu-install-e2e",
    "real-engine-etcd",
    "single-host-restart-and-workload-recovery",
    "single-host-backup-restore",
    "single-host-upgrade-rollback",
    "single-host-load-soak",
    "negative-authorization-and-secure-defaults",
    "signed-artifacts-and-provenance",
    "maintainer-approval",
)

CROSS_PATH_REQUIRED = (
    "reproducible-clean-build",
    "artifact-commit-digest-identity",
    "unit-race-contract-integration-package-source-vulnerability",
    "sbom-dependency-supply-chain",
    "signed-artifacts-and-provenance",
    "install-uninstall-reinstall",
    "operator-runbooks",
    "published-rc-and-user-feedback",
    "final-go-no-go",
)

ALLOWED_STATUSES = {
    "not-run",
    "prepared",
    "in-progress",
    "blocked",
    "failed",
    "passed",
}
SHA256 = re.compile(r"[a-f0-9]{64}\Z")
COMMIT = re.compile(r"[0-9a-f]{40}\Z")


def parse_manifest(text: str) -> dict:
    """Parse JSON while rejecting duplicate object members at every level."""

    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate JSON key: " + key)
            result[key] = value
        return result

    value = json.loads(text, object_pairs_hook=unique)
    if not isinstance(value, dict):
        raise ValueError("manifest must be an object")
    return value


def _validate_evidence(name: str, gate: dict, root: Path, commit: str) -> list[str]:
    problems: list[str] = []
    if gate.get("sourceCommit") != commit:
        problems.append("GATE_COMMIT_MISMATCH:" + name)

    try:
        executed = gate["executedAt"]
        dt = datetime.datetime.fromisoformat(executed.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            raise ValueError
        age = datetime.datetime.now(datetime.timezone.utc) - dt
        if age < datetime.timedelta(minutes=-5) or age > datetime.timedelta(days=30):
            raise ValueError
    except (KeyError, AttributeError, TypeError, ValueError):
        problems.append("EVIDENCE_TIME_INVALID:" + name)

    path = gate.get("evidence")
    sha = gate.get("sha256")
    if not isinstance(path, str) or not isinstance(sha, str) or not SHA256.fullmatch(sha):
        problems.append("EVIDENCE_REFERENCE_INVALID:" + name)
        return problems

    rel = Path(path)
    if rel.is_absolute() or ".." in rel.parts or not rel.parts or rel.parts[0] != "evidence":
        problems.append("EVIDENCE_PATH_INVALID:" + name)
        return problems

    evidence = root / rel
    if any(
        (root / Path(*rel.parts[:index])).is_symlink()
        for index in range(1, len(rel.parts) + 1)
    ) or not evidence.is_file():
        problems.append("EVIDENCE_MISSING_OR_SYMLINK:" + name)
        return problems
    if evidence.stat().st_size > 50_000_000:
        problems.append("EVIDENCE_TOO_LARGE:" + name)
    elif hashlib.sha256(evidence.read_bytes()).hexdigest() != sha:
        problems.append("EVIDENCE_DIGEST_MISMATCH:" + name)
    return problems


def _validate_gate_map(
    field: str, required: tuple[str, ...], value: object, root: Path, commit: str
) -> list[str]:
    problems: list[str] = []
    if not isinstance(value, dict):
        return ["GATE_INVENTORY_INVALID:" + field]
    expected = set(required)
    if set(value) != expected:
        problems.append("GATE_INVENTORY_INVALID:" + field)
    for name in required:
        gate = value.get(name)
        if not isinstance(gate, dict):
            problems.append("GATE_NOT_PASSED:" + name)
            continue
        status = gate.get("status")
        if status not in ALLOWED_STATUSES:
            problems.append("GATE_STATUS_INVALID:" + name)
        if status != "passed":
            problems.append("GATE_NOT_PASSED:" + name)
            continue
        problems.extend(_validate_evidence(name, gate, root, commit))
    return problems


def validate(m: dict, root: Path, commit: str) -> list[str]:
    """Return explicit blockers; an empty list is only a consistency result."""

    problems: list[str] = []
    if m.get("schema") != "werftkern/native-qualification/v1":
        problems.append("SCHEMA_INVALID")
    if m.get("scope") != "native-single-host-production":
        problems.append("NATIVE_SCOPE_REQUIRED")
    if m.get("nativeScopeFile") != "release/native-production-scope.json":
        problems.append("NATIVE_SCOPE_FILE_INVALID")
    if m.get("exactCandidateRequired") is not True:
        problems.append("EXACT_CANDIDATE_REQUIRED")
    if m.get("productionReady") is not False:
        problems.append("MANIFEST_CANNOT_CLAIM_PRODUCTION")
    if m.get("qualificationStatus") != "not-qualified":
        problems.append("QUALIFICATION_STATUS_INVALID")
    if not COMMIT.fullmatch(commit) or m.get("sourceCommit") != commit:
        problems.append("SOURCE_COMMIT_MISMATCH")

    problems.extend(_validate_gate_map("gates", REQUIRED, m.get("gates"), root, commit))
    problems.extend(
        _validate_gate_map(
            "crossPathGates", CROSS_PATH_REQUIRED, m.get("crossPathGates"), root, commit
        )
    )
    return problems


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--manifest", type=Path, default=Path("release/native-qualification.json")
    )
    parser.add_argument("--commit", required=True)
    parser.add_argument("--root", type=Path, default=Path("."))
    args = parser.parse_args()
    try:
        if args.manifest.stat().st_size > 2_000_000:
            raise ValueError("manifest too large")
        manifest = parse_manifest(args.manifest.read_text(encoding="utf-8"))
        problems = validate(manifest, args.root.resolve(), args.commit)
    except (OSError, ValueError, TypeError, AttributeError, json.JSONDecodeError):
        problems = ["MANIFEST_INVALID"]
    print(
        json.dumps(
            {
                "productionReady": False,
                "evidenceConsistent": not problems,
                "status": "BLOCKED" if problems else "EVIDENCE_CONSISTENCY_PASSED",
                "blockers": problems,
                "notice": (
                    "Content consistency only. Independent producer authentication, "
                    "protected approval and the native production gates are required."
                ),
            },
            indent=2,
        )
    )
    raise SystemExit(1 if problems else 0)
