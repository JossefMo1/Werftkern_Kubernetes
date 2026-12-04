import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[2]
WORKFLOW = ROOT / ".github" / "workflows" / "native-release-publish.yml"


class NativeReleasePublicationWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = WORKFLOW.read_text(encoding="utf-8")

    def test_publication_is_manual_and_explicitly_non_production(self):
        self.assertIn("workflow_dispatch:", self.text)
        self.assertNotIn("  push:", self.text)
        self.assertIn("PUBLISH_RC_ASSETS_ONLY", self.text)
        self.assertIn('"productionReady": False', self.text)
        self.assertIn("productionReady remains false", self.text)

    def test_exact_candidate_and_signed_workflow_are_required(self):
        self.assertIn("refs/tags/$CANDIDATE_TAG^{commit}", self.text)
        self.assertIn("native-rc.yml", self.text)
        self.assertIn("gh run download", self.text)
        self.assertIn("native-candidate-identity.json", self.text)
        self.assertIn("check-native-rc-identity-contract.py", self.text)
        self.assertIn("check-native-supply-chain-contract.py", self.text)
        self.assertIn("attestations/build-provenance.sigstore.json", self.text)
        self.assertIn("attestations/sbom.sigstore.json", self.text)

    def test_existing_release_must_be_empty_and_upload_cannot_overwrite(self):
        self.assertIn("jq '.assets | length'", self.text)
        self.assertIn("= 0", self.text)
        self.assertIn("gh release upload", self.text)
        self.assertNotIn("--clobber", self.text)
        self.assertIn("Verify every uploaded asset is present and non-empty", self.text)

    def test_receipt_never_claims_production(self):
        self.assertIn('"assetsUploaded": False', self.text)
        self.assertIn('"qualification": "release-asset-publication-only; not production evidence"', self.text)
        self.assertIn('"productionReady": False', self.text)


if __name__ == "__main__":
    unittest.main()
