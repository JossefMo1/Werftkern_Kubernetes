import json
import pathlib
import re
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[2]
WORKFLOW = ROOT / ".github" / "workflows" / "native-rc.yml"
PLAN = ROOT / "release" / "native-rc-plan.json"


class NativeRcWorkflowContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workflow = WORKFLOW.read_text(encoding="utf-8")
        cls.plan = json.loads(PLAN.read_text(encoding="utf-8"))

    def test_workflow_is_tag_only_and_never_publishes(self):
        self.assertIn("tags:\n      - 'v0.2.0-rc.*'", self.workflow)
        self.assertNotIn("workflow_dispatch:", self.workflow)
        self.assertNotIn("branches:", self.workflow)
        self.assertNotIn("gh release create", self.workflow)
        self.assertNotIn("build-kubernetes-deb.sh", self.workflow)
        self.assertIn("without publishing a release", self.workflow)

    def test_identity_is_bound_to_exact_positive_rc_tag_and_commit(self):
        self.assertIn("^v0\\.2\\.0-rc\\.[1-9][0-9]*$", self.workflow)
        self.assertIn('test "$(git rev-parse "$GITHUB_REF^{commit}")" = "$GITHUB_SHA"', self.workflow)
        self.assertIn("WERFT_NATIVE_RC_TAG: ${{ github.ref_name }}", self.workflow)
        self.assertIn("scripts/check-native-rc-identity-contract.py", self.workflow)
        self.assertIn('test "$(dpkg-deb -f "$second" Version)" = "0.2.0~rc', self.workflow)

    def test_attestation_action_is_commit_pinned_with_minimum_permissions(self):
        self.assertGreaterEqual(
            self.workflow.count("actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6"),
            3,
        )
        self.assertIn("id-token: write", self.workflow)
        self.assertIn("attestations: write", self.workflow)
        self.assertIn("contents: read", self.workflow)
        self.assertNotIn("contents: write", self.workflow)
        self.assertIn('--source-digest "$GITHUB_SHA"', self.workflow)
        self.assertIn('--source-ref "$GITHUB_REF"', self.workflow)
        self.assertIn('--signer-workflow "$signer"', self.workflow)
        self.assertIn("--deny-self-hosted-runners", self.workflow)

    def test_quality_checks_happen_before_first_signature(self):
        checks = self.workflow.index("Run release, security and privacy checks before signing")
        signing = self.workflow.index("Sign SLSA build provenance with GitHub OIDC")
        self.assertLess(checks, signing)
        for marker in (
            "go test -race -count=1",
            "go vet ./...",
            "govulncheck@v1.9.0",
            "scripts/check-public-source.py",
            "scripts/audit-git-history.py",
            "scripts/check-native-security-gate.py",
        ):
            self.assertIn(marker, self.workflow)

    def test_attestation_checksums_are_relative_to_uploaded_artifact_root(self):
        self.assertIn(
            "sha256sum attestations/*.json attestation-summary.json > ATTESTATION_SHA256SUMS",
            self.workflow,
        )
        self.assertIn("sha256sum --check ATTESTATION_SHA256SUMS", self.workflow)
        self.assertNotIn(
            "sha256sum release-assets/attestations/*.json release-assets/attestation-summary.json",
            self.workflow,
        )

    def test_signed_rc_still_cannot_claim_production(self):
        self.assertIn(".qualified=false", self.workflow)
        self.assertIn(".productionReady=false", self.workflow)
        self.assertIn(".productionReady == false", self.workflow)
        self.assertEqual(self.plan["status"], "workflow-preparation-not-tagged")
        self.assertEqual(self.plan["plannedTag"], "v0.2.0-rc.1")
        self.assertIsNone(self.plan["sourceCommit"])
        self.assertFalse(self.plan["productionReady"])
        self.assertFalse(self.plan["promotion"]["releaseAllowed"])
        self.assertTrue(self.plan["maintainerReview"]["independentFromImplementation"])

    def test_every_external_action_is_pinned_to_a_full_commit(self):
        for action, ref in re.findall(r"uses:\s+([^@\s]+)@([^\s]+)", self.workflow):
            self.assertRegex(ref, r"^[0-9a-f]{40}$", f"{action} is not commit-pinned")


if __name__ == "__main__":
    unittest.main()
