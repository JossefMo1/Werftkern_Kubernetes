#!/usr/bin/env python3
"""Consolidate Native RC evidence without granting production readiness.

The report is deliberately fail-closed. It binds the release-candidate identity,
the tracker, the native qualification manifest, and operator documentation to one
explicit RC commit. It never authenticates GitHub Release metadata, replaces live
Ubuntu evidence, or changes productionReady.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

COMMIT_RE = re.compile(r"^[0-9a-f]{40}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
DIGEST_RE = re.compile(r"^sha256:[0-9a-f]{64}$")
RC_TAG_RE = re.compile(r"^v[0-9]+\.[0-9]+\.[0-9]+-rc\.[1-9][0-9]*$")
DOCUMENTS = (
    Path("docs/STATUS.md"),
    Path("docs/ROADMAP.md"),
    Path("docs/PRODUCTION-E2E-PLAN-DE.md"),
)


def parse_json(path: Path) -> dict[str, Any]:
    """Read a small JSON object and reject duplicate keys and symlink paths."""

    def unique(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key: {key}")
            result[key] = value
        return result

    if path.is_symlink() or not path.is_file():
        raise ValueError(f"missing or symlinked file: {path}")
    if path.stat().st_size > 2_000_000:
        raise ValueError(f"file too large: {path}")
    value = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if not isinstance(value, dict):
        raise ValueError(f"JSON root is not an object: {path}")
    return value


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate(
    root: Path,
    tracker_path: Path,
    qualification_path: Path,
    candidate_tag: str,
    source_commit: str,
) -> dict[str, Any]:
    blockers: list[str] = []
    root = root.resolve()

    if not COMMIT_RE.fullmatch(source_commit):
        blockers.append("SOURCE_COMMIT_INVALID")
    if not RC_TAG_RE.fullmatch(candidate_tag):
        blockers.append("CANDIDATE_TAG_INVALID")

    try:
        tracker = parse_json(root / tracker_path)
    except (OSError, ValueError, json.JSONDecodeError):
        tracker = {}
        blockers.append("TRACKER_INVALID")

    try:
        qualification = parse_json(root / qualification_path)
    except (OSError, ValueError, json.JSONDecodeError):
        qualification = {}
        blockers.append("QUALIFICATION_MANIFEST_INVALID")

    candidate = tracker.get("releaseCandidate")
    if not isinstance(candidate, dict):
        candidate = {}
        blockers.append("TRACKER_RELEASE_CANDIDATE_INVALID")

    tracker_commit = tracker.get("codeCommit")
    if tracker_commit is not None and tracker_commit != source_commit:
        blockers.append("TRACKER_CODE_COMMIT_MISMATCH")
    if tracker.get("productionReady") is not False:
        blockers.append("TRACKER_PRODUCTION_READY_MUST_REMAIN_FALSE")
    decision = tracker.get("decision")
    if not isinstance(decision, dict) or decision.get("status") != "no-go":
        blockers.append("TRACKER_DECISION_MUST_REMAIN_NO_GO")

    countdown = tracker.get("countdown")
    open_points = countdown.get("openCriticalPoints", []) if isinstance(countdown, dict) else []
    if not isinstance(open_points, list) or not all(
        isinstance(point, int) for point in open_points
    ):
        blockers.append("TRACKER_OPEN_POINTS_INVALID")
        open_points = []
    for point in (91, 92, 93, 94, 95):
        if point not in open_points:
            blockers.append(f"TRACKER_POINT_{point}_MUST_REMAIN_OPEN")

    candidate_identity_ok = True
    if candidate.get("tag") != candidate_tag:
        blockers.append("RC_TAG_MISMATCH")
        candidate_identity_ok = False
    if candidate.get("sourceCommit") != source_commit:
        blockers.append("RC_SOURCE_COMMIT_MISMATCH")
        candidate_identity_ok = False
    if candidate.get("tagRef") != f"refs/tags/{candidate_tag}":
        blockers.append("RC_TAG_REF_MISMATCH")
        candidate_identity_ok = False
    if not isinstance(candidate.get("packageSha256"), str) or not SHA256_RE.fullmatch(
        candidate.get("packageSha256", "")
    ):
        blockers.append("RC_PACKAGE_DIGEST_INVALID")
        candidate_identity_ok = False
    if not isinstance(candidate.get("artifactDigest"), str) or not DIGEST_RE.fullmatch(
        candidate.get("artifactDigest", "")
    ):
        blockers.append("RC_ARTIFACT_DIGEST_INVALID")
        candidate_identity_ok = False

    metadata = candidate.get("releaseMetadata")
    publication_ok = True
    if not isinstance(metadata, dict):
        blockers.append("RC_RELEASE_METADATA_INVALID")
        publication_ok = False
    else:
        if metadata.get("preRelease") is not True:
            blockers.append("RC_RELEASE_MUST_REMAIN_PRERELEASE")
            publication_ok = False
        if metadata.get("immutable") is not True:
            blockers.append("RC_RELEASE_NOT_IMMUTABLE")
            publication_ok = False
        assets = metadata.get("assets")
        if not isinstance(assets, list) or not assets:
            blockers.append("RC_RELEASE_ASSETS_MISSING")
            publication_ok = False
        elif len({item for item in assets if isinstance(item, str)}) != len(assets):
            blockers.append("RC_RELEASE_ASSET_NAMES_NOT_UNIQUE")
            publication_ok = False

    live = tracker.get("currentMainQualification")
    live_binding_ok = True
    if not isinstance(live, dict):
        blockers.append("TRACKER_LIVE_QUALIFICATION_INVALID")
        live = {}
        live_binding_ok = False
    for field in ("sourceCommit", "checkoutCommit"):
        if live.get(field) != source_commit:
            blockers.append(f"LIVE_{field.upper()}_MISMATCH")
            live_binding_ok = False
    package_sha = candidate.get("packageSha256")
    if live.get("packageSha256") != package_sha:
        blockers.append("LIVE_PACKAGE_DIGEST_MISMATCH")
        live_binding_ok = False
    artifact_digests = live.get("artifactDigests")
    if not isinstance(artifact_digests, dict):
        blockers.append("LIVE_ARTIFACT_DIGESTS_INVALID")
        live_binding_ok = False
        artifact_digests = {}
    if artifact_digests.get("rc") != candidate.get("artifactDigest"):
        blockers.append("LIVE_RC_ARTIFACT_DIGEST_MISMATCH")
        live_binding_ok = False
    for name in ("vm", "upgrade", "load"):
        if not isinstance(artifact_digests.get(name), str) or not DIGEST_RE.fullmatch(
            artifact_digests.get(name, "")
        ):
            blockers.append(f"LIVE_{name.upper()}_ARTIFACT_DIGEST_INVALID")
            live_binding_ok = False

    qualification_ok = True
    if qualification.get("sourceCommit") != source_commit:
        blockers.append("QUALIFICATION_SOURCE_COMMIT_MISMATCH")
        qualification_ok = False
    if qualification.get("qualificationStatus") != "qualified":
        blockers.append("QUALIFICATION_NOT_QUALIFIED")
        qualification_ok = False
    if qualification.get("productionReady") is not False:
        blockers.append("QUALIFICATION_PRODUCTION_READY_MUST_REMAIN_FALSE")
        qualification_ok = False

    documentation_ok = True
    required_markers = (
        source_commit,
        str(package_sha),
        "productionReady=false",
        candidate_tag,
    )
    for document in DOCUMENTS:
        path = root / document
        try:
            if path.is_symlink() or not path.is_file():
                raise OSError
            content = path.read_text(encoding="utf-8")
        except OSError:
            blockers.append(f"DOCUMENT_MISSING:{document}")
            documentation_ok = False
            continue
        missing = [marker for marker in required_markers if marker not in content]
        if missing:
            blockers.append(f"DOCUMENT_MARKERS_MISSING:{document}")
            documentation_ok = False

    report = {
        "schema": "werftkern/native-rc-evidence-consolidation/v1",
        "candidateTag": candidate_tag,
        "sourceCommit": source_commit,
        "tracker": str(tracker_path),
        "qualificationManifest": str(qualification_path),
        "checks": {
            "candidateIdentity": "passed" if candidate_identity_ok else "blocked",
            "sameCommitLiveBinding": "passed" if live_binding_ok else "blocked",
            "qualificationManifest": "passed" if qualification_ok else "blocked",
            "releasePublicationMetadata": "passed" if publication_ok else "blocked",
            "operatorDocumentation": "passed" if documentation_ok else "blocked",
            "noGoBoundary": (
                "passed"
                if tracker.get("productionReady") is False
                and isinstance(decision, dict)
                and decision.get("status") == "no-go"
                else "blocked"
            ),
        },
        "status": "passed" if not blockers else "blocked",
        "blockers": sorted(set(blockers)),
        "openPoints": sorted(set(open_points)),
        "productionReady": False,
        "qualification": "same-commit-evidence-consolidation-only; not production evidence",
        "evidenceBoundary": (
            "This report does not authenticate GitHub Release metadata, live Ubuntu "
            "runs, signatures, provenance, user feedback, maintainer approval, or Go/No-Go."
        ),
        "trackerSha256": file_sha256(root / tracker_path)
        if (root / tracker_path).is_file()
        else None,
        "qualificationSha256": file_sha256(root / qualification_path)
        if (root / qualification_path).is_file()
        else None,
    }
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--tracker", type=Path, default=Path("release/production-tracker.json"))
    parser.add_argument(
        "--qualification",
        type=Path,
        default=Path("release/native-qualification.json"),
    )
    parser.add_argument("--candidate-tag", required=True)
    parser.add_argument("--source-commit", required=True)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    report = validate(
        args.root,
        args.tracker,
        args.qualification,
        args.candidate_tag,
        args.source_commit,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
