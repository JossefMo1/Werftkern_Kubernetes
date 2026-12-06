import pathlib
import re
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[2]
CI = ROOT / ".github" / "workflows" / "ci.yml"
SCRIPT = ROOT / "scripts" / "test-agent-compat.sh"
BASELINE = "67f5617188a8536d0ce915267a27ed552e55687e"
BUNDLE_SHA256 = "ae14dd172a8286876b0f6d8f1b2806d4d1da5012ca633b48cf1eecad5a9b7fd8"


class Dev3CompatibilityGateContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ci = CI.read_text(encoding="utf-8")
        cls.script = SCRIPT.read_text(encoding="utf-8")

    def test_ci_checks_exact_baseline_and_records_blocked_status(self):
        self.assertIn(
            f"git cat-file -e '{BASELINE}^{{commit}}'",
            self.ci,
        )
        self.assertIn("WERFT_COMPAT_BASE_AVAILABLE=false", self.ci)
        self.assertIn(
            '"previousAgentCompatibilityVerified":false',
            self.ci,
        )
        self.assertIn(
            "if: env.WERFT_COMPAT_BASE_AVAILABLE == 'true'",
            self.ci,
        )

    def test_compatibility_script_requires_external_bundle_when_baseline_is_absent(self):
        self.assertIn(
            'if [[ -z "${WERFT_PREVIOUS_BUNDLE:-}" ]]',
            self.script,
        )
        self.assertIn("no mock fallback", self.script)
        self.assertIn(BUNDLE_SHA256, self.script)
        self.assertIn("scripts/validate-dev3-baseline.py", self.script)
        self.assertIn("WERFT_COMPAT_MANIFEST", self.script)

    def test_compatibility_step_is_not_unconditionally_enabled(self):
        step = re.search(
            r"- name: Actual previous-agent executable compatibility.*?(?=\n      - name:)",
            self.ci,
            flags=re.DOTALL,
        )
        self.assertIsNotNone(step)
        assert step is not None
        self.assertIn(
            "if: env.WERFT_COMPAT_BASE_AVAILABLE == 'true'",
            step.group(0),
        )


if __name__ == "__main__":
    unittest.main()
