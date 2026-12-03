#!/usr/bin/env python3
"""Fail-closed contract for the Native SBOM/manifest/digest chain.

This is a release preflight only. The current unsigned experimental package must
remain BLOCKED: the contract never turns productionReady on and never treats
missing signing or provenance as success.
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
MANIFEST_SCHEMA = "werftkern/native-release-manifest/v1"
SBOM_NAMESPACE_PREFIX = "https://werftkern.dev/spdx/native/"


def sha256_file(path: pathlib.Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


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


def sha256_field(value: Any, label: str, blockers: list[str]) -> str | None:
    if not isinstance(value, str) or not SHA256_RE.fullmatch(value):
        blockers.append(f"{label}_DIGEST_INVALID")
        return None
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", required=True, type=pathlib.Path)
    parser.add_argument("--sbom", required=True, type=pathlib.Path)
    parser.add_argument("--manifest", required=True, type=pathlib.Path)
    parser.add_argument("--source-commit", required=True)
    parser.add_argument("--reproducible-build", required=True, type=pathlib.Path)
    parser.add_argument("--output", required=True, type=pathlib.Path)
    args = parser.parse_args()

    blockers: list[str] = []
    commit = args.source_commit
    if not COMMIT_RE.fullmatch(commit):
        blockers.append("SOURCE_COMMIT_INVALID")

    package_sha: str | None = None
    try:
        if args.package.is_symlink() or not args.package.is_file():
            blockers.append("PACKAGE_MISSING_OR_SYMLINK")
        else:
            package_sha = sha256_file(args.package)
    except OSError:
        blockers.append("PACKAGE_UNREADABLE")

    sbom = load_json(args.sbom, blockers, "sbom")
    manifest = load_json(args.manifest, blockers, "manifest")
    reproducible = load_json(args.reproducible_build, blockers, "reproducible_build")
    sbom_sha: str | None = None
    manifest_sha: str | None = None
    reproducible_sha: str | None = None
    first_build_sha: str | None = None
    second_build_sha: str | None = None
    try:
        if sbom is not None:
            sbom_sha = sha256_file(args.sbom)
        if manifest is not None:
            manifest_sha = sha256_file(args.manifest)
        if reproducible is not None:
            reproducible_sha = sha256_file(args.reproducible_build)
    except OSError:
        blockers.append("SUPPLY_CHAIN_FILE_UNREADABLE")

    artifact = manifest.get("artifact") if manifest else None
    sbom_ref = manifest.get("sbom") if manifest else None
    if not isinstance(artifact, dict):
        blockers.append("MANIFEST_ARTIFACT_INVALID")
        artifact = {}
    if not isinstance(sbom_ref, dict):
        blockers.append("MANIFEST_SBOM_INVALID")
        sbom_ref = {}

    if manifest is not None:
        if manifest.get("schema") != MANIFEST_SCHEMA:
            blockers.append("MANIFEST_SCHEMA_INVALID")
        if manifest.get("sourceCommit") != commit:
            blockers.append("MANIFEST_SOURCE_COMMIT_MISMATCH")
        if manifest.get("reproducibleBuild") is not True:
            blockers.append("REPRODUCIBLE_BUILD_NOT_CONFIRMED")
        if manifest.get("qualified") is not False:
            blockers.append("QUALIFICATION_MUST_REMAIN_FALSE")
        if manifest.get("productionReady") is not False:
            blockers.append("PRODUCTION_READY_MUST_REMAIN_FALSE")
        if manifest.get("signed") is not True and manifest.get("signed") is not False:
            blockers.append("SIGNED_FLAG_INVALID")
    if reproducible is not None:
        if reproducible.get("sourceCommit") != commit:
            blockers.append("REPRODUCIBLE_SOURCE_COMMIT_MISMATCH")
        first_build_sha = sha256_field(reproducible.get("firstSha256"), "REPRODUCIBLE_FIRST", blockers)
        second_build_sha = sha256_field(reproducible.get("secondSha256"), "REPRODUCIBLE_SECOND", blockers)
        if first_build_sha is not None and second_build_sha is not None and first_build_sha != second_build_sha:
            blockers.append("REPRODUCIBLE_DIGESTS_MISMATCH")
        if package_sha is None or reproducible.get("packageSha256") != package_sha:
            blockers.append("REPRODUCIBLE_ARTIFACT_DIGEST_MISMATCH")
        if package_sha is not None and (first_build_sha != package_sha or second_build_sha != package_sha):
            blockers.append("REPRODUCIBLE_BUILD_DIGEST_MISMATCH")
        if reproducible.get("equal") is not True or reproducible.get("reproducible") is not True:
            blockers.append("REPRODUCIBLE_EVIDENCE_NOT_VERIFIED")

    artifact_ref = sha256_field(artifact.get("sha256"), "ARTIFACT", blockers)
    if package_sha is not None and artifact_ref is not None and artifact_ref != package_sha:
        blockers.append("ARTIFACT_DIGEST_MISMATCH")
    sbom_ref_sha = sha256_field(sbom_ref.get("sha256"), "SBOM", blockers)
    if sbom_sha is not None and sbom_ref_sha is not None and sbom_ref_sha != sbom_sha:
        blockers.append("SBOM_DIGEST_MISMATCH")
    expected_namespace = SBOM_NAMESPACE_PREFIX + commit
    if sbom is not None:
        if sbom.get("spdxVersion") != "SPDX-2.3":
            blockers.append("SBOM_FORMAT_INVALID")
        if sbom.get("documentNamespace") != expected_namespace:
            blockers.append("SBOM_SOURCE_COMMIT_MISMATCH")
        packages = sbom.get("packages")
        roots = []
        if isinstance(packages, list):
            roots = [
                item
                for item in packages
                if isinstance(item, dict)
                and item.get("name") == artifact.get("name")
                and item.get("versionInfo") == artifact.get("version")
            ]
        if len(roots) != 1:
            blockers.append("SBOM_ROOT_PACKAGE_INVALID")
        else:
            checksums = roots[0].get("checksums")
            values = {
                item.get("checksumValue")
                for item in checksums
                if isinstance(item, dict) and item.get("algorithm") == "SHA256"
            } if isinstance(checksums, list) else set()
            if package_sha is None or values != {package_sha}:
                blockers.append("SBOM_PACKAGE_DIGEST_MISMATCH")
    if sbom_ref.get("documentNamespace") != expected_namespace:
        blockers.append("MANIFEST_SBOM_NAMESPACE_MISMATCH")

    signing = manifest.get("signing") if manifest else None
    provenance = manifest.get("provenance") if manifest else None

    def require_verified_binding(value: Any, label: str) -> None:
        if not isinstance(value, dict) or value.get("status") != "verified":
            blockers.append(f"{label}_NOT_VERIFIED")
            return
        if value.get("sourceCommit") != commit:
            blockers.append(f"{label}_SOURCE_COMMIT_MISMATCH")
        if package_sha is None or value.get("artifactSha256") != package_sha:
            blockers.append(f"{label}_ARTIFACT_DIGEST_MISMATCH")
        if sbom_sha is None or value.get("sbomSha256") != sbom_sha:
            blockers.append(f"{label}_SBOM_DIGEST_MISMATCH")

    require_verified_binding(signing, "SIGNATURE")
    require_verified_binding(provenance, "PROVENANCE")
    if isinstance(signing, dict) and signing.get("status") == "verified" and manifest.get("signed") is not True:
        blockers.append("SIGNED_FLAG_EVIDENCE_MISMATCH")

    report = {
        "schema": "werftkern/native-supply-chain-contract/v1",
        "sourceCommit": commit,
        "packageSha256": package_sha,
        "sbomSha256": sbom_sha,
        "manifestSha256": manifest_sha,
        "reproducibleBuildEvidenceSha256": reproducible_sha,
        "firstBuildSha256": first_build_sha,
        "secondBuildSha256": second_build_sha,
        "checks": {
            "manifestSourceAndSchema": "passed" if "MANIFEST_SCHEMA_INVALID" not in blockers and "MANIFEST_SOURCE_COMMIT_MISMATCH" not in blockers else "blocked",
            "packageDigestBinding": "passed" if "ARTIFACT_DIGEST_MISMATCH" not in blockers and package_sha is not None and artifact_ref is not None else "blocked",
            "sbomDigestBinding": "passed" if "SBOM_DIGEST_MISMATCH" not in blockers and sbom_sha is not None and sbom_ref_sha is not None else "blocked",
            "sbomSourceAndPackageBinding": "passed" if not any(item.startswith("SBOM_") for item in blockers) else "blocked",
            "reproducibleBuild": "passed" if "REPRODUCIBLE_BUILD_NOT_CONFIRMED" not in blockers else "blocked",
            "reproducibleBuildEvidence": "passed" if reproducible is not None and not any(item.startswith("REPRODUCIBLE_") for item in blockers) else "blocked",
            "signing": "passed" if not any(item.startswith("SIGNATURE_") for item in blockers) else "blocked",
            "provenance": "passed" if not any(item.startswith("PROVENANCE_") for item in blockers) else "blocked",
        },
        "status": "passed" if not blockers else "blocked",
        "blockers": sorted(set(blockers)),
        "productionReady": False,
        "qualification": "digest-bound-supply-chain-preflight-only; not production evidence",
        "evidenceBoundary": "No immutable RC, signature, provenance or maintainer approval is inferred from this contract.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if not blockers else 1


if __name__ == "__main__":
    sys.exit(main())
