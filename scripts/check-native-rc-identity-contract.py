#!/usr/bin/env python3
"""Fail-closed identity contract for a Native release candidate.

This preflight verifies that a candidate is represented by an explicit immutable
RC tag and that the release manifest points to the same source commit. It never
turns productionReady on and does not replace live qualification, signing,
provenance, or maintainer approval.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import sys
from typing import Any

COMMIT_RE = re.compile(r"^[0-9a-f]{40}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
RC_TAG_RE = re.compile(r"^v([0-9]+\.[0-9]+\.[0-9]+)-rc\.([1-9][0-9]*)$")
IDENTITY_SCHEMA = "werftkern/native-candidate-identity/v1"
MANIFEST_SCHEMA = "werftkern/native-release-manifest/v1"


def load_json(path: pathlib.Path, blockers: list[str], label: str) -> dict[str, Any] | None:
    try:
        if path.is_symlink() or not path.is_file():
            blockers.append(f"{label.upper()}_MISSING_OR_SYMLINK")
            return None
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        blockers.append(f"{label.upper()}_INVALID")
        return None
    if not isinstance(value, dict):
        blockers.append(f"{label.upper()}_ROOT_INVALID")
        return None
    return value


def sha256_file(path: pathlib.Path) -> str | None:
    try:
        digest = hashlib.sha256()
        with path.open("rb") as handle:
            for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                digest.update(chunk)
        return digest.hexdigest()
    except OSError:
        return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--identity", required=True, type=pathlib.Path)
    parser.add_argument("--manifest", required=True, type=pathlib.Path)
    parser.add_argument("--source-commit", required=True)
    parser.add_argument("--output", required=True, type=pathlib.Path)
    args = parser.parse_args()

    blockers: list[str] = []
    commit = args.source_commit
    if not COMMIT_RE.fullmatch(commit):
        blockers.append("SOURCE_COMMIT_INVALID")

    identity = load_json(args.identity, blockers, "candidate_identity")
    manifest = load_json(args.manifest, blockers, "manifest")
    identity_sha = sha256_file(args.identity)
    manifest_sha = sha256_file(args.manifest)
    if identity_sha is None:
        blockers.append("CANDIDATE_IDENTITY_UNREADABLE")
    if manifest_sha is None:
        blockers.append("MANIFEST_UNREADABLE")

    tag: str | None = None
    tag_ref: str | None = None
    if identity is not None:
        if identity.get("schema") != IDENTITY_SCHEMA:
            blockers.append("CANDIDATE_IDENTITY_SCHEMA_INVALID")
        tag = identity.get("tag") if isinstance(identity.get("tag"), str) else None
        tag_ref = identity.get("tagRef") if isinstance(identity.get("tagRef"), str) else None
        if tag is None or not RC_TAG_RE.fullmatch(tag):
            blockers.append("CANDIDATE_RC_TAG_INVALID")
        if tag_ref != (f"refs/tags/{tag}" if tag else None):
            blockers.append("CANDIDATE_TAG_REF_MISMATCH")
        if identity.get("sourceCommit") != commit:
            blockers.append("CANDIDATE_SOURCE_COMMIT_MISMATCH")
        if identity.get("immutable") is not True:
            blockers.append("CANDIDATE_NOT_IMMUTABLE")
        if identity.get("refType") != "tag":
            blockers.append("CANDIDATE_REF_TYPE_INVALID")

    artifact_sha: str | None = None
    if manifest is not None:
        if manifest.get("schema") != MANIFEST_SCHEMA:
            blockers.append("MANIFEST_SCHEMA_INVALID")
        if manifest.get("sourceCommit") != commit:
            blockers.append("MANIFEST_SOURCE_COMMIT_MISMATCH")
        if manifest.get("candidateTag") != tag:
            blockers.append("MANIFEST_CANDIDATE_TAG_MISMATCH")
        if manifest.get("candidateRef") != tag_ref:
            blockers.append("MANIFEST_CANDIDATE_REF_MISMATCH")
        if manifest.get("reproducibleBuild") is not True:
            blockers.append("MANIFEST_REPRODUCIBILITY_NOT_CONFIRMED")
        artifact = manifest.get("artifact")
        if not isinstance(artifact, dict):
            blockers.append("MANIFEST_ARTIFACT_INVALID")
        else:
            artifact_sha = artifact.get("sha256") if isinstance(artifact.get("sha256"), str) else None
            if artifact_sha is None or not SHA256_RE.fullmatch(artifact_sha):
                blockers.append("MANIFEST_ARTIFACT_DIGEST_INVALID")
            if tag is not None:
                match = RC_TAG_RE.fullmatch(tag)
                expected_version = f"{match.group(1)}~rc{match.group(2)}" if match else None
                if artifact.get("version") != expected_version:
                    blockers.append("MANIFEST_RC_VERSION_MISMATCH")
        if manifest.get("qualified") is not False:
            blockers.append("MANIFEST_QUALIFICATION_MUST_REMAIN_FALSE")
        if manifest.get("productionReady") is not False:
            blockers.append("MANIFEST_PRODUCTION_READY_MUST_REMAIN_FALSE")

    report = {
        "schema": "werftkern/native-candidate-identity-contract/v1",
        "identitySha256": identity_sha,
        "manifestSha256": manifest_sha,
        "candidateTag": tag,
        "candidateRef": tag_ref,
        "sourceCommit": commit,
        "checks": {
            "candidateIdentity": "passed" if not any(item.startswith("CANDIDATE_") for item in blockers) else "blocked",
            "manifestSourceCommit": "passed" if "MANIFEST_SOURCE_COMMIT_MISMATCH" not in blockers else "blocked",
            "manifestArtifactDigest": "passed" if artifact_sha is not None and "MANIFEST_ARTIFACT_DIGEST_INVALID" not in blockers else "blocked",
            "reproducibleManifest": "passed" if "MANIFEST_REPRODUCIBILITY_NOT_CONFIRMED" not in blockers else "blocked",
        },
        "status": "passed" if not blockers else "blocked",
        "blockers": sorted(set(blockers)),
        "productionReady": False,
        "qualification": "immutable-rc-identity-preflight-only; not production evidence",
        "evidenceBoundary": "Identity does not prove live Ubuntu qualification, SBOM, signatures, provenance, feedback, or maintainer approval.",
    }
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 1 if blockers else 0


if __name__ == "__main__":
    raise SystemExit(main())
