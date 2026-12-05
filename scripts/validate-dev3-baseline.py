#!/usr/bin/env python3
"""Validate the maintainer-delivered dev.3 compatibility bundle manifest.

The historical source commit is intentionally not stored in this repository.  A
future privileged compatibility run may provide the bundle and a sidecar JSON
manifest.  This checker binds that sidecar to the approved commit, package
identity, architecture and pinned SHA-256 before any source is unpacked.  It
does not authenticate a signature or grant production readiness.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

SHA256 = re.compile(r"[a-f0-9]{64}\\Z")
COMMIT = re.compile(r"[0-9a-f]{40}\\Z")
MAX_MANIFEST_BYTES = 2 * 1024 * 1024
MAX_BUNDLE_BYTES = 2 * 1024 * 1024 * 1024


class BaselineBlocked(ValueError):
    """The supplied baseline is not an approved, self-consistent input."""


def parse_unique(text: str) -> dict[str, Any]:
    def unique(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for key, value in pairs:
            if key in result:
                raise BaselineBlocked("MANIFEST_DUPLICATE_KEY:" + key)
            result[key] = value
        return result

    try:
        value = json.loads(text, object_pairs_hook=unique)
    except (json.JSONDecodeError, TypeError) as exc:
        raise BaselineBlocked("MANIFEST_JSON_INVALID") from exc
    if not isinstance(value, dict):
        raise BaselineBlocked("MANIFEST_OBJECT_REQUIRED")
    return value


def regular_file(path: Path, label: str, max_bytes: int) -> Path:
    try:
        if path.is_symlink():
            raise BaselineBlocked(label + "_SYMLINK_REJECTED")
        resolved = path.resolve(strict=True)
    except OSError as exc:
        raise BaselineBlocked(label + "_NOT_READABLE") from exc
    if resolved.is_symlink() or not resolved.is_file():
        raise BaselineBlocked(label + "_REGULAR_FILE_REQUIRED")
    if resolved.stat().st_size > max_bytes:
        raise BaselineBlocked(label + "_TOO_LARGE")
    return resolved


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate(manifest_path: Path, bundle_path: Path, commit: str,
             expected_bundle_sha256: str) -> dict[str, Any]:
    if not COMMIT.fullmatch(commit):
        raise BaselineBlocked("EXPECTED_COMMIT_INVALID")
    if not SHA256.fullmatch(expected_bundle_sha256):
        raise BaselineBlocked("EXPECTED_BUNDLE_SHA256_INVALID")

    manifest = regular_file(manifest_path, "MANIFEST", MAX_MANIFEST_BYTES)
    bundle = regular_file(bundle_path, "BUNDLE", MAX_BUNDLE_BYTES)
    document = parse_unique(manifest.read_text(encoding="utf-8"))

    required = {
        "schema",
        "sourceCommit",
        "bundleName",
        "bundleSha256",
        "releaseVersion",
        "packageVersion",
        "architecture",
        "verification",
        "productionReady",
    }
    if set(document) != required:
        raise BaselineBlocked("MANIFEST_FIELDS_INVALID")
    if document["schema"] != "werftkern/dev3-baseline/v1":
        raise BaselineBlocked("MANIFEST_SCHEMA_INVALID")
    if document["sourceCommit"] != commit:
        raise BaselineBlocked("BASELINE_COMMIT_MISMATCH")
    if document["bundleName"] != bundle.name:
        raise BaselineBlocked("BASELINE_BUNDLE_NAME_MISMATCH")
    if document["releaseVersion"] != "0.2.0-dev.3":
        raise BaselineBlocked("BASELINE_RELEASE_VERSION_INVALID")
    if document["packageVersion"] != "0.2.0~dev3":
        raise BaselineBlocked("BASELINE_PACKAGE_VERSION_INVALID")
    if document["architecture"] != "amd64":
        raise BaselineBlocked("BASELINE_ARCHITECTURE_INVALID")
    if document["verification"] != "sha256-pinned-maintainer-delivery":
        raise BaselineBlocked("BASELINE_VERIFICATION_METHOD_INVALID")
    if document["productionReady"] is not False:
        raise BaselineBlocked("BASELINE_CANNOT_CLAIM_PRODUCTION")
    bundle_sha = document["bundleSha256"]
    if not isinstance(bundle_sha, str) or not SHA256.fullmatch(bundle_sha):
        raise BaselineBlocked("BASELINE_BUNDLE_SHA256_INVALID")
    if bundle_sha != expected_bundle_sha256:
        raise BaselineBlocked("BASELINE_BUNDLE_SHA256_NOT_APPROVED")

    actual = sha256_file(bundle)
    if actual != expected_bundle_sha256 or actual != bundle_sha:
        raise BaselineBlocked("BASELINE_BUNDLE_SHA256_MISMATCH")

    return {
        "status": "passed",
        "schema": "werftkern/dev3-baseline/v1",
        "sourceCommit": commit,
        "bundleSha256": actual,
        "releaseVersion": document["releaseVersion"],
        "packageVersion": document["packageVersion"],
        "architecture": document["architecture"],
        "productionReady": False,
        "manifestValidated": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--bundle", type=Path, required=True)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--expected-bundle-sha256", required=True)
    args = parser.parse_args()
    try:
        result = validate(
            args.manifest,
            args.bundle,
            args.commit,
            args.expected_bundle_sha256,
        )
    except (BaselineBlocked, OSError, UnicodeError):
        # Keep filesystem contents and untrusted manifest text out of logs.
        print(json.dumps({"status": "BLOCKED", "productionReady": False}))
        return 3
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
