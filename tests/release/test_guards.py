import datetime
import hashlib
import importlib.util
import json
import pathlib
import tempfile
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[2]


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


release = load("check-release")
public = load("check-public-source")


class Guards(unittest.TestCase):
    def test_duplicate_manifest_keys_are_rejected(self):
        with self.assertRaises(ValueError):
            release.parse_manifest('{"schema":"one","schema":"two"}')

    def manifest(self, root):
        (root / "evidence").mkdir()
        body = b"independent test fixture, NOT production evidence"
        (root / "evidence" / "a.txt").write_bytes(body)
        sha = "a" * 40
        evidence_sha = hashlib.sha256(body).hexdigest()
        now = datetime.datetime.now(datetime.timezone.utc).isoformat()

        def gate_map(names):
            return {
                name: {
                    "status": "passed",
                    "sourceCommit": sha,
                    "executedAt": now,
                    "evidence": "evidence/a.txt",
                    "sha256": evidence_sha,
                }
                for name in names
            }

        manifest = {
            "schema": "werftkern/native-qualification/v1",
            "scope": "native-single-host-production",
            "nativeScopeFile": "release/native-production-scope.json",
            "sourceCommit": sha,
            "exactCandidateRequired": True,
            "productionReady": False,
            "qualificationStatus": "not-qualified",
            "gates": gate_map(release.REQUIRED),
            "crossPathGates": gate_map(release.CROSS_PATH_REQUIRED),
        }
        return manifest, sha

    def test_actual_native_release_is_blocked_without_old_feature_noise(self):
        manifest = json.loads((ROOT / "release/native-qualification.json").read_text())
        problems = release.validate(manifest, ROOT, "a" * 40)
        self.assertIn("SOURCE_COMMIT_MISMATCH", problems)
        self.assertIn("GATE_NOT_PASSED:unit-race", problems)
        self.assertNotIn("FEATURE_NOT_QUALIFIED:K20-001", problems)
        self.assertNotIn("GATE_NOT_PASSED:multi-node-network", problems)

    def test_valid_native_mechanical_fixture(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            manifest, commit = self.manifest(root)
            self.assertEqual(release.validate(manifest, root, commit), [])

    def test_missing_native_gate(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            manifest, commit = self.manifest(root)
            del manifest["gates"]["real-engine-etcd"]
            self.assertIn(
                "GATE_INVENTORY_INVALID:gates", release.validate(manifest, root, commit)
            )
            self.assertIn(
                "GATE_NOT_PASSED:real-engine-etcd", release.validate(manifest, root, commit)
            )

    def test_mismatched_commit_or_contents(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            manifest, commit = self.manifest(root)
            self.assertTrue(release.validate(manifest, root, "b" * 40))
            (root / "evidence" / "a.txt").write_text("changed")
            self.assertTrue(release.validate(manifest, root, commit))
            self.assertIn(
                "EVIDENCE_DIGEST_MISMATCH:unit-race",
                release.validate(manifest, root, commit),
            )

    def test_traversal_and_symlink(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            manifest, commit = self.manifest(root)
            manifest["gates"]["unit-race"]["evidence"] = "../outside"
            self.assertIn(
                "EVIDENCE_PATH_INVALID:unit-race",
                release.validate(manifest, root, commit),
            )
            manifest["gates"]["unit-race"]["evidence"] = "evidence/link"
            (root / "evidence" / "link").symlink_to(root / "evidence" / "a.txt")
            self.assertIn(
                "EVIDENCE_MISSING_OR_SYMLINK:unit-race",
                release.validate(manifest, root, commit),
            )

    def test_legacy_full_masterplan_manifest_is_not_native_release_evidence(self):
        legacy = json.loads((ROOT / "release/qualification.json").read_text())
        problems = release.validate(legacy, ROOT, "a" * 40)
        self.assertIn("SCHEMA_INVALID", problems)
        self.assertIn("NATIVE_SCOPE_REQUIRED", problems)
        self.assertNotIn("FEATURE_NOT_QUALIFIED:K20-001", problems)

    def test_public_lint_detects_key_without_disclosing_it(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            value = "-----BEGIN " + "PRIVATE KEY-----\nSENSITIVE"
            (root / "oops.txt").write_text(value)
            findings = public.scan(root)
            self.assertTrue(findings["findings"])
            self.assertNotIn("SENSITIVE", json.dumps(findings))


if __name__ == "__main__":
    unittest.main()
