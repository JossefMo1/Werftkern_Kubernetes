import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[2]
WORKFLOW = ROOT / ".github" / "workflows" / "ci.yml"
HARNESS = ROOT / "tests" / "e2e" / "ubuntu-upgrade-rollback.sh"


class UpgradeRollbackContractTests(unittest.TestCase):
    def test_workflow_preserves_baseline_without_breaking_single_package_vm_job(self):
        workflow = WORKFLOW.read_text()
        self.assertIn("name: upgrade-lab-current-source-baseline", workflow)
        self.assertIn("upgrade-lab-baseline.json", workflow)
        self.assertIn('"historicalCompatibilityVerified"] is False', workflow)
        self.assertIn('metadata["repository"] == repository', workflow)
        self.assertIn('metadata["workflowRunId"] == int(run_id)', workflow)
        self.assertIn('metadata["ref"] == ref', workflow)
        self.assertIn('metadata["sourceCommit"] == candidate', workflow)
        self.assertIn('metadata["packageSha256"] == package_sha', workflow)
        self.assertIn('"provenanceStatus"] == "ci-context-only; not signed provenance"', workflow)
        self.assertIn("real-upgrade-rollback:", workflow)
        self.assertIn("run_real_upgrade_rollback", workflow)
        self.assertIn("[run-real-upgrade-rollback]", workflow)
        self.assertIn("actions/download-artifact", workflow)
        self.assertIn("tests/e2e/ubuntu-upgrade-rollback.sh", workflow)
        self.assertIn("test \"$(find \"$PWD/target-artifacts\" -name '*.deb' -type f | wc -l)\" -eq 1", workflow)
        self.assertIn("name: native-rc-package", workflow)
        self.assertIn("target_release_version=\"0.2.0-rc.${GITHUB_REF_NAME##*.}\"", workflow)
        self.assertIn('productionReady":false', workflow)

    def test_harness_binds_source_packages_and_qualifies_both_directions(self):
        content = HARNESS.read_text()
        self.assertIn("WERFT_CANDIDATE_COMMIT", content)
        self.assertIn("BUILD-INFO.json", content)
        self.assertIn("openssl genpkey -algorithm ED25519", content)
        self.assertIn("openssl pkeyutl -sign -rawin", content)
        self.assertIn("werft-ops upgrade apply", content)
        self.assertIn("werft-ops upgrade rollback", content)
        self.assertIn("werft-ops upgrade finish", content)
        self.assertIn("completed-runtime-verified", content)
        self.assertIn("qualification", content)
        self.assertIn('"productionReady": False', content)
        self.assertIn("assert_ready 2", content)
        self.assertIn("assert_schema", content)
        self.assertIn("werft health --all --json --expected-version", content)
        self.assertIn("same-schema-v2-no-migration-required", content)
        self.assertIn("same-schema-explicit-only", content)
        self.assertIn('"stateSchemaAfterRollback"', content)
        self.assertIn('WERFT_TARGET_RELEASE_VERSION', content)
        self.assertIn('WERFT_TARGET_PACKAGE_VERSION', content)
        self.assertIn('target_release_version', content)
        self.assertIn('target_package_version', content)
        self.assertIn("python3 - \"$status_file\" <<'PY'", content)
        self.assertNotIn('<<\'PY"', content)


if __name__ == "__main__":
    unittest.main()
