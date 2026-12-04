from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]


class UbuntuE2ECandidateBindingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.script = (ROOT / "tests/e2e/ubuntu-vm.sh").read_text()
        cls.workflow = (ROOT / ".github/workflows/ci.yml").read_text()

    def test_script_requires_source_sha_and_matches_package_build_info(self):
        self.assertIn('WERFT_CANDIDATE_COMMIT must be a full source SHA', self.script)
        self.assertIn('rev-parse HEAD', self.script)
        self.assertIn('Package BUILD-INFO commit does not match candidate SHA', self.script)
        self.assertIn('info.get("qualified") is not False', self.script)
        self.assertIn('info.get("signed") is not False', self.script)

    def test_script_records_candidate_and_artifact_identity(self):
        for field in (
            'sourceCommit',
            'checkoutCommit',
            'workflowRunId',
            'workflow',
            'packageName',
            'packageSha256',
        ):
            self.assertIn(field, self.script)

    def test_workflow_passes_and_rechecks_exact_candidate_identity(self):
        for value in (
            'ref: ${{ github.sha }}',
            'WERFT_CANDIDATE_COMMIT="$GITHUB_SHA"',
            'WERFT_CANDIDATE_RUN_ID="$GITHUB_RUN_ID"',
            'WERFT_CANDIDATE_WORKFLOW="$GITHUB_WORKFLOW"',
            'candidate binding mismatch',
            'assert result["status"] == "passed"',
        ):
            self.assertIn(value, self.workflow)


    def test_script_exercises_same_cluster_restore_rejection_without_mutation(self):
        for value in (
            'stage=backup-same-cluster-rejection',
            'RESTORE_REQUIRES_A_NEW_CLUSTER_IDENTITY',
            'same-cluster restore unexpectedly succeeded',
            'restore_before',
            'restore_after',
        ):
            self.assertIn(value, self.script)


    def test_script_rejects_invalid_state_without_mutation_and_reviews_journal(self):
        for value in (
            "stage=invalid-state-rejection",
            "IMAGE_DIGEST_REQUIRED",
            "invalid-state-rejection.json",
            "stateUnchanged",
            "stage=error-journal",
            "error-journal-review.json",
            "unexpectedErrorLines",
            "unexpectedMarkers",
            "redact_marker",
            "known_expected",
            "connection refused",
            "knownExpectedMarkers",
            "leakMarkers",
        ):
            self.assertIn(value, self.script)

    def test_workflow_exports_negative_state_and_journal_evidence(self):
        workflow = self.workflow
        self.assertIn(
            "invalid-state-rejection.json error-journal-review.json",
            workflow,
        )

    def test_script_treats_omitted_false_paused_as_false(self):
        self.assertIn('s.get("paused", False)', self.script)
        self.assertNotIn('s["paused"]', self.script)


    def test_script_covers_dashboard_auth_and_process_recovery(self):
        for value in (
            "stage=dashboard",
            "dashboard_code",
            "LOGIN_REQUIRED",
            "dashboard-state.json",
            "stage=process-failure",
            "docker kill",
            "process failure did not produce a replacement container",
        ):
            self.assertIn(value, self.script)

    def test_script_records_backup_digest_without_uploading_backup_contents(self):
        for value in (
            "config.backup.sha256",
            "sha256sum config.backup",
            "dashboard-state.json",
        ):
            self.assertIn(value, self.script)

    def test_script_exercises_positive_restore_on_new_identity(self):
        for value in (
            "stage=positive-data-loss-and-restore",
            "mv /etc/werftkern",
            "mv /var/lib/werftkern",
            "RESTORED_PAUSED_REVIEW_SOURCE_FENCING_AND_NODE_SELECTORS",
            "restore-status-paused.json",
            "stage=positive-restore-resume",
            "restore-status-after-resume.json",
            "restore-new-identity.json",
            "restore-failure-diagnostics.txt",
            "sourceClusterId",
            "targetClusterId",
        ):
            self.assertIn(value, self.script)

    def test_target_restore_validation_treats_omitted_secrets_as_empty(self):
        self.assertIn('state.get("secrets", {})', self.script)
        self.assertNotIn('state["secrets"]', self.script)


    def test_resume_validation_treats_omitted_false_paused_as_false(self):
        self.assertIn('workload.get("paused", False)', self.script)
        self.assertNotIn('workload["paused"] is False', self.script)


    def test_script_checks_dashboard_after_restore(self):
        for value in (
            "stage=dashboard-after-restore",
            "dashboard-state-after-restore.json",
            "state[\"clusterId\"] == sys.argv[2]",
        ):
            self.assertIn(value, self.script)


    def test_workflow_allowlists_only_non_secret_live_evidence(self):
        workflow = self.workflow
        self.assertIn("dashboard.html dashboard-state.json dashboard-state-after-restore.json config.backup.sha256", workflow)
        self.assertIn("restore-source-cluster-id.txt restore-target-cluster-id.txt", workflow)
        self.assertIn("restore-status-paused.json restore-status-after-resume.json", workflow)
        self.assertIn("restore-new-identity.json", workflow)
        self.assertNotIn("private/config.backup", workflow)


if __name__ == "__main__":
    unittest.main()
