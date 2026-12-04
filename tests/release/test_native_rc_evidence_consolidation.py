import importlib.util
import json
from pathlib import Path
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "native_rc_evidence_consolidation",
    ROOT / "scripts/check-native-rc-evidence-consolidation.py",
)
CHECK = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(CHECK)

TAG = "v0.2.0-rc.1"
COMMIT = "a" * 40
PACKAGE = "b" * 64
RC_ARTIFACT = "sha256:" + "c" * 64
LIVE_DIGEST = "sha256:" + "d" * 64


def write_fixture(
    root: Path,
    *,
    qualification_source: str | None = COMMIT,
    immutable: bool = True,
    assets: list[str] | None = None,
    live_source: str = COMMIT,
) -> None:
    tracker = {
        "productionReady": False,
        "codeCommit": COMMIT,
        "decision": {"status": "no-go"},
        "countdown": {"openCriticalPoints": [91, 92, 93, 94, 95]},
        "releaseCandidate": {
            "tag": TAG,
            "sourceCommit": COMMIT,
            "tagRef": "refs/tags/" + TAG,
            "packageSha256": PACKAGE,
            "artifactDigest": RC_ARTIFACT,
            "releaseMetadata": {
                "immutable": immutable,
                "preRelease": True,
                "assets": ["werftkern.deb"] if assets is None else assets,
            },
        },
        "currentMainQualification": {
            "sourceCommit": live_source,
            "checkoutCommit": live_source,
            "packageSha256": PACKAGE,
            "artifactDigests": {
                "rc": RC_ARTIFACT,
                "vm": LIVE_DIGEST,
                "upgrade": LIVE_DIGEST,
                "load": LIVE_DIGEST,
            },
        },
    }
    qualification = {
        "sourceCommit": qualification_source,
        "qualificationStatus": "qualified",
        "productionReady": False,
    }
    (root / "release").mkdir()
    (root / "docs").mkdir()
    (root / "release/production-tracker.json").write_text(
        json.dumps(tracker), encoding="utf-8"
    )
    (root / "release/native-qualification.json").write_text(
        json.dumps(qualification), encoding="utf-8"
    )
    markers = f"{COMMIT} {PACKAGE} productionReady=false {TAG}"
    for path in CHECK.DOCUMENTS:
        (root / path).write_text(markers, encoding="utf-8")


class NativeRcEvidenceConsolidationTests(unittest.TestCase):
    def run_check(self, root: Path, commit: str = COMMIT):
        return CHECK.validate(
            root,
            Path("release/production-tracker.json"),
            Path("release/native-qualification.json"),
            TAG,
            commit,
        )

    def test_same_commit_bundle_passes_but_never_claims_production(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_fixture(root)
            report = self.run_check(root)
            self.assertEqual(report["status"], "passed", report["blockers"])
            self.assertFalse(report["productionReady"])
            self.assertEqual(report["checks"]["sameCommitLiveBinding"], "passed")
            self.assertEqual(report["checks"]["noGoBoundary"], "passed")

    def test_unqualified_rc1_is_blocked_without_mutating_production_state(self):
        report = self.run_check(ROOT, "db27ffd49965aea952e13826e0899960b4a5898a")
        self.assertEqual(report["status"], "blocked")
        self.assertFalse(report["productionReady"])
        self.assertIn("RC_RELEASE_NOT_IMMUTABLE", report["blockers"])
        self.assertIn("RC_RELEASE_ASSETS_MISSING", report["blockers"])
        self.assertIn("QUALIFICATION_SOURCE_COMMIT_MISMATCH", report["blockers"])

    def test_live_commit_drift_is_blocked(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_fixture(root, live_source="e" * 40)
            report = self.run_check(root)
            self.assertIn("LIVE_SOURCECOMMIT_MISMATCH", report["blockers"])
            self.assertIn("LIVE_CHECKOUTCOMMIT_MISMATCH", report["blockers"])
            self.assertEqual(report["checks"]["sameCommitLiveBinding"], "blocked")

    def test_open_consolidation_points_cannot_be_silently_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_fixture(root)
            tracker_path = root / "release/production-tracker.json"
            tracker = json.loads(tracker_path.read_text(encoding="utf-8"))
            tracker["countdown"]["openCriticalPoints"].remove(93)
            tracker_path.write_text(json.dumps(tracker), encoding="utf-8")
            report = self.run_check(root)
            self.assertIn("TRACKER_POINT_93_MUST_REMAIN_OPEN", report["blockers"])

    def test_ci_records_consolidation_report_without_allowing_a_claim(self):
        workflow = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
        self.assertIn("check-native-rc-evidence-consolidation.py", workflow)
        self.assertIn("native-rc-evidence-consolidation.json", workflow)
        self.assertIn('test "$consolidation_status" -eq 0 -o "$consolidation_status" -eq 1', workflow)
        self.assertIn('assert not d["productionReady"]', workflow)

    def test_duplicate_json_keys_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "duplicate.json"
            path.write_text('{"status":"one","status":"two"}', encoding="utf-8")
            with self.assertRaises(ValueError):
                CHECK.parse_json(path)


if __name__ == "__main__":
    unittest.main()
