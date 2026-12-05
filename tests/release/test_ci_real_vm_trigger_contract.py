from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]
CI_WORKFLOW = ROOT / ".github" / "workflows" / "ci.yml"


class RealVmTriggerContractTests(unittest.TestCase):
    def test_real_vm_requires_explicit_candidate_trigger(self):
        workflow = CI_WORKFLOW.read_text(encoding="utf-8")
        self.assertIn(
            "github.event_name == 'workflow_dispatch' && inputs.run_real_vm_e2e",
            workflow,
        )
        self.assertIn(
            "github.event_name == 'push' && startsWith(github.ref, 'refs/tags/v0.2.0-rc.')",
            workflow,
        )
        self.assertIn(
            "github.event_name == 'push' && github.ref == 'refs/heads/main'",
            workflow,
        )
        self.assertIn(
            "contains(github.event.head_commit.message, '[run-real-vm-e2e]')",
            workflow,
        )

    def test_malformed_rc_tag_is_rejected_before_live_gates(self):
        workflow = CI_WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("Reject malformed RC trigger tags", workflow)
        self.assertIn("${GITHUB_REF_NAME:-}\\\" =~ ^v0\\\\.2\\\\.0-rc\\\\.[1-9][0-9]*$", workflow)

    def test_unmarked_main_push_is_not_a_vm_trigger(self):
        workflow = CI_WORKFLOW.read_text(encoding="utf-8")
        marker_guard = (
            "github.event_name == 'push' && github.ref == 'refs/heads/main' &&\n"
            "        contains(github.event.head_commit.message, '[run-real-vm-e2e]')"
        )
        self.assertIn(marker_guard, workflow)

    def test_rc_tag_uses_a_tag_built_package_for_every_live_gate(self):
        workflow = CI_WORKFLOW.read_text(encoding="utf-8")
        for value in (
            "Build the exact RC package for tag-triggered live gates",
            "WERFT_NATIVE_RC_TAG: ${{ github.ref_name }}",
            "name: native-rc-package",
            "path: rc-artifacts",
            "find \"$PWD/rc-artifacts\" -name 'werftkern_*~rc*_amd64.deb'",
            "WERFT_TARGET_RELEASE_VERSION=\"$target_release_version\"",
            "WERFT_TARGET_PACKAGE_VERSION=\"$target_package_version\"",
            "WERFT_EXPECTED_RUNTIME_VERSION=\"$expected_runtime_version\"",
        ):
            self.assertIn(value, workflow)
        for job in ("real-vm:", "real-upgrade-rollback:", "real-load-soak:"):
            start = workflow.index(job)
            section = workflow[start:]
            self.assertIn("startsWith(github.ref, 'refs/tags/v0.2.0-rc.')", section)


if __name__ == "__main__":
    unittest.main()
