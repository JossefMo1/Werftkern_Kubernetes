import hashlib
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "check-native-supply-chain-contract.py"
COMMIT = "a" * 40


class NativeSupplyChainContractTests(unittest.TestCase):
    def _fixture(self, *, verified: bool = False):
        temp = tempfile.TemporaryDirectory()
        root = pathlib.Path(temp.name)
        package = root / "werftkern.deb"
        package.write_bytes(b"deterministic-package-bytes")
        package_sha = hashlib.sha256(package.read_bytes()).hexdigest()
        sbom = root / "native-sbom.spdx.json"
        namespace = f"https://werftkern.dev/spdx/native/{COMMIT}"
        sbom.write_text(
            json.dumps(
                {
                    "spdxVersion": "SPDX-2.3",
                    "documentNamespace": namespace,
                    "packages": [
                        {
                            "name": "werftkern",
                            "versionInfo": "0.2.0~dev4",
                            "checksums": [
                                {"algorithm": "SHA256", "checksumValue": package_sha}
                            ],
                        }
                    ],
                }
            )
            + "\n",
            encoding="utf-8",
        )
        sbom_sha = hashlib.sha256(sbom.read_bytes()).hexdigest()
        manifest = {
            "schema": "werftkern/native-release-manifest/v1",
            "sourceCommit": COMMIT,
            "artifact": {
                "name": "werftkern",
                "version": "0.2.0~dev4",
                "sha256": package_sha,
            },
            "sbom": {
                "sha256": sbom_sha,
                "documentNamespace": namespace,
            },
            "reproducibleBuild": True,
            "qualified": False,
            "signed": False,
        }
        if verified:
            manifest["signed"] = True
            binding = {
                "status": "verified",
                "sourceCommit": COMMIT,
                "artifactSha256": package_sha,
                "sbomSha256": sbom_sha,
            }
            manifest["signing"] = binding
            manifest["provenance"] = dict(binding)
        manifest_path = root / "native-release-manifest.json"
        manifest_path.write_text(json.dumps(manifest) + "\n", encoding="utf-8")
        output = root / "contract.json"
        return temp, package, sbom, manifest_path, output

    def _run(self, package, sbom, manifest, output):
        return subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "--package",
                str(package),
                "--sbom",
                str(sbom),
                "--manifest",
                str(manifest),
                "--source-commit",
                COMMIT,
                "--output",
                str(output),
            ],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_unsigned_manifest_is_blocked_without_production_claim(self):
        temp, package, sbom, manifest, output = self._fixture()
        with temp:
            result = self._run(package, sbom, manifest, output)
            self.assertEqual(result.returncode, 1, result.stderr)
            report = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(report["status"], "blocked")
            self.assertIn("SIGNATURE_NOT_VERIFIED", report["blockers"])
            self.assertIn("PROVENANCE_NOT_VERIFIED", report["blockers"])
            self.assertFalse(report["productionReady"])

    def test_tampered_package_digest_is_blocked(self):
        temp, package, sbom, manifest, output = self._fixture(verified=True)
        with temp:
            value = json.loads(manifest.read_text(encoding="utf-8"))
            value["artifact"]["sha256"] = "0" * 64
            manifest.write_text(json.dumps(value) + "\n", encoding="utf-8")
            result = self._run(package, sbom, manifest, output)
            self.assertEqual(result.returncode, 1, result.stderr)
            report = json.loads(output.read_text(encoding="utf-8"))
            self.assertIn("ARTIFACT_DIGEST_MISMATCH", report["blockers"])
            self.assertIn("SIGNATURE_ARTIFACT_DIGEST_MISMATCH", report["blockers"])

    def test_verified_binding_is_explicit_but_never_production_ready(self):
        temp, package, sbom, manifest, output = self._fixture(verified=True)
        with temp:
            result = self._run(package, sbom, manifest, output)
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(report["status"], "passed")
            self.assertFalse(report["productionReady"])


if __name__ == "__main__":
    unittest.main()
