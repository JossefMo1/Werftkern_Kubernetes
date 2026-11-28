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

    def test_unmarked_main_push_is_not_a_vm_trigger(self):
        workflow = CI_WORKFLOW.read_text(encoding="utf-8")
        marker_guard = (
            "github.event_name == 'push' && github.ref == 'refs/heads/main' &&\n"
            "        contains(github.event.head_commit.message, '[run-real-vm-e2e]')"
        )
        self.assertIn(marker_guard, workflow)


if __name__ == "__main__":
    unittest.main()
