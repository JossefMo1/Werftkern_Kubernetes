import hashlib
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "validate-dev3-baseline.py"
COMMIT = "0123456789abcdef0123456789abcdef01234567"


class Dev3BaselineManifestTests(unittest.TestCase):
    def make_inputs(self, root: pathlib.Path, *, commit: str = COMMIT,
                    bundle_sha: str | None = None):
        bundle = root / "legacy-dev3.bundle"
        bundle.write_bytes(b"approved compatibility fixture")
        digest = hashlib.sha256(bundle.read_bytes()).hexdigest()
        manifest = root / "legacy-dev3.manifest.json"
        manifest.write_text(
            json.dumps(
                {
                    "schema": "werftkern/dev3-baseline/v1",
                    "sourceCommit": commit,
                    "bundleName": bundle.name,
                    "bundleSha256": bundle_sha or digest,
                    "releaseVersion": "0.2.0-dev.3",
                    "packageVersion": "0.2.0~dev3",
                    "architecture": "amd64",
                    "verification": "sha256-pinned-maintainer-delivery",
                    "productionReady": False,
                }
            )
            + "\n",
            encoding="utf-8",
        )
        return manifest, bundle, digest

    def invoke(self, manifest: pathlib.Path, bundle: pathlib.Path, digest: str,
               commit: str = COMMIT):
        return subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "--manifest",
                str(manifest),
                "--bundle",
                str(bundle),
                "--commit",
                commit,
                "--expected-bundle-sha256",
                digest,
            ],
            capture_output=True,
            text=True,
            check=False,
            timeout=15,
        )

    def test_valid_manifest_binds_bundle_and_commit(self):
        with tempfile.TemporaryDirectory() as directory:
            manifest, bundle, digest = self.make_inputs(pathlib.Path(directory))
            process = self.invoke(manifest, bundle, digest)
            self.assertEqual(process.returncode, 0, process.stdout + process.stderr)
            result = json.loads(process.stdout)
            self.assertEqual(result["status"], "passed")
            self.assertEqual(result["sourceCommit"], COMMIT)
            self.assertEqual(result["bundleSha256"], digest)
            self.assertFalse(result["productionReady"])

    def test_commit_mismatch_is_blocked(self):
        with tempfile.TemporaryDirectory() as directory:
            manifest, bundle, digest = self.make_inputs(
                pathlib.Path(directory), commit="f" * 40
            )
            process = self.invoke(manifest, bundle, digest)
            self.assertEqual(process.returncode, 3)
            self.assertEqual(json.loads(process.stdout)["status"], "BLOCKED")

    def test_digest_mismatch_is_blocked_before_unpack(self):
        with tempfile.TemporaryDirectory() as directory:
            manifest, bundle, digest = self.make_inputs(
                pathlib.Path(directory), bundle_sha="0" * 64
            )
            process = self.invoke(manifest, bundle, digest)
            self.assertEqual(process.returncode, 3)
            self.assertEqual(json.loads(process.stdout)["status"], "BLOCKED")

    def test_duplicate_manifest_key_is_blocked(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            manifest, bundle, digest = self.make_inputs(root)
            manifest.write_text(
                '{"schema":"werftkern/dev3-baseline/v1",'
                '"schema":"werftkern/dev3-baseline/v1"}\n',
                encoding="utf-8",
            )
            process = self.invoke(manifest, bundle, digest)
            self.assertEqual(process.returncode, 3)
            self.assertEqual(json.loads(process.stdout)["status"], "BLOCKED")


if __name__ == "__main__":
    unittest.main()
