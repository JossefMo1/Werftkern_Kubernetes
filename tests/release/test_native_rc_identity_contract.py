import hashlib
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "check-native-rc-identity-contract.py"
COMMIT = "a" * 40
TAG = "v0.2.0-rc.1"


class NativeRcIdentityContractTests(unittest.TestCase):
    def _fixture(self):
        temp = tempfile.TemporaryDirectory()
        root = pathlib.Path(temp.name)
        identity = root / "candidate-identity.json"
        identity.write_text(
            json.dumps(
                {
                    "schema": "werftkern/native-candidate-identity/v1",
                    "tag": TAG,
                    "tagRef": f"refs/tags/{TAG}",
                    "sourceCommit": COMMIT,
                    "immutable": True,
                    "refType": "tag",
                }
            )
            + "\n",
            encoding="utf-8",
        )
        manifest = root / "native-release-manifest.json"
        manifest.write_text(
            json.dumps(
                {
                    "schema": "werftkern/native-release-manifest/v1",
                    "sourceCommit": COMMIT,
                    "candidateTag": TAG,
                    "candidateRef": f"refs/tags/{TAG}",
                    "artifact": {
                        "name": "werftkern",
                        "version": "0.2.0~rc1",
                        "sha256": "b" * 64,
                    },
                    "reproducibleBuild": True,
                    "qualified": False,
                    "signed": False,
                    "productionReady": False,
                }
            )
            + "\n",
            encoding="utf-8",
        )
        output = root / "contract.json"
        return temp, identity, manifest, output

    def _run(self, identity, manifest, output, commit=COMMIT):
        return subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "--identity",
                str(identity),
                "--manifest",
                str(manifest),
                "--source-commit",
                commit,
                "--output",
                str(output),
            ],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_valid_immutable_rc_identity_is_explicit_but_not_production_ready(self):
        temp, identity, manifest, output = self._fixture()
        with temp:
            result = self._run(identity, manifest, output)
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(report["status"], "passed")
            self.assertEqual(report["checks"]["candidateIdentity"], "passed")
            self.assertFalse(report["productionReady"])

    def test_mutable_or_experimental_identity_is_blocked(self):
        temp, identity, manifest, output = self._fixture()
        with temp:
            value = json.loads(identity.read_text(encoding="utf-8"))
            value["tag"] = "v0.2.0-dev.4-test.17"
            value["tagRef"] = "refs/tags/v0.2.0-dev.4-test.17"
            value["immutable"] = False
            identity.write_text(json.dumps(value) + "\n", encoding="utf-8")
            result = self._run(identity, manifest, output)
            self.assertEqual(result.returncode, 1, result.stderr)
            report = json.loads(output.read_text(encoding="utf-8"))
            self.assertIn("CANDIDATE_RC_TAG_INVALID", report["blockers"])
            self.assertIn("CANDIDATE_NOT_IMMUTABLE", report["blockers"])
            self.assertEqual(report["checks"]["candidateIdentity"], "blocked")

    def test_manifest_source_commit_mismatch_is_blocked(self):
        temp, identity, manifest, output = self._fixture()
        with temp:
            value = json.loads(manifest.read_text(encoding="utf-8"))
            value["sourceCommit"] = "c" * 40
            manifest.write_text(json.dumps(value) + "\n", encoding="utf-8")
            result = self._run(identity, manifest, output)
            self.assertEqual(result.returncode, 1, result.stderr)
            report = json.loads(output.read_text(encoding="utf-8"))
            self.assertIn("MANIFEST_SOURCE_COMMIT_MISMATCH", report["blockers"])
            self.assertEqual(report["checks"]["manifestSourceCommit"], "blocked")

    def test_manifest_tag_and_package_version_must_match_rc_identity(self):
        temp, identity, manifest, output = self._fixture()
        with temp:
            value = json.loads(manifest.read_text(encoding="utf-8"))
            value["candidateTag"] = "v0.2.0-rc.2"
            value["artifact"]["version"] = "0.2.0~dev4"
            manifest.write_text(json.dumps(value) + "\n", encoding="utf-8")
            result = self._run(identity, manifest, output)
            self.assertEqual(result.returncode, 1, result.stderr)
            report = json.loads(output.read_text(encoding="utf-8"))
            self.assertIn("MANIFEST_CANDIDATE_TAG_MISMATCH", report["blockers"])
            self.assertIn("MANIFEST_RC_VERSION_MISMATCH", report["blockers"])


if __name__ == "__main__":
    unittest.main()
