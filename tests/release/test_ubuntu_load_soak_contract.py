import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[2]
WORKFLOW = ROOT / ".github" / "workflows" / "ci.yml"
HARNESS = ROOT / "tests" / "e2e" / "ubuntu-load-soak.sh"


class UbuntuLoadSoakContractTests(unittest.TestCase):
    def test_harness_is_fail_closed_and_binds_exact_candidate(self):
        content = HARNESS.read_text()
        for value in (
            'WERFT_DISPOSABLE_VM=1',
            'WERFT_CANDIDATE_COMMIT',
            'rev-parse HEAD',
            'Package BUILD-INFO commit does not match candidate SHA',
            'info.get("qualified") is not False',
            'info.get("signed") is not False',
            'productionReady": False',
            'unqualified-lab-mechanics-only; not production evidence',
        ):
            self.assertIn(value, content)

    def test_harness_has_bounded_runtime_and_real_workload_probes(self):
        content = HARNESS.read_text()
        for value in (
            'WERFT_LOAD_SOAK_SECONDS',
            'WERFT_EXPECTED_RUNTIME_VERSION',
            'le 300',
            'samples < min_samples',
            'werft status --json',
            'werft health --all --json --expected-version',
            'werft endpoints demo',
            'curl --fail',
            'werft demo --replicas 2 --wait',
            'werft delete demo',
        ):
            self.assertIn(value, content)

    def test_harness_records_resource_and_leak_observations(self):
        content = HARNESS.read_text()
        for value in (
            'initialRssKiB',
            'peakRssKiB',
            'rssGrowthKiB',
            'peakServiceCpuPercent',
            '"leakCheck"',
            '"errorLogReview"',
            'journalctl --no-pager',
            'journal_error_lines',
            'journal_known_transient',
            'journal_known_informational',
            'journal_unexpected_error_lines',
            'journal_leak_markers',
            'journal_redacted_errors_by_unit',
            '"knownTransientMarkers"',
            '"knownInformationalMarkers"',
            '"unexpectedErrorLines"',
            '"allowlistedTransient"',
            'systemctl show -p MainPID',
            'ps -p',
        ):
            self.assertIn(value, content)

    def test_workflow_exposes_explicit_live_gate_and_allowlist(self):
        workflow = WORKFLOW.read_text()
        for value in (
            'run_real_load_soak',
            'real-load-soak:',
            '[run-real-load-soak]',
            'tests/e2e/ubuntu-load-soak.sh',
            'actual-ubuntu-load-soak-evidence',
            'name: native-rc-package',
            'expected_runtime_version="0.2.0-rc.${GITHUB_REF_NAME##*.}"',
            'WERFT_EXPECTED_RUNTIME_VERSION="$expected_runtime_version"',
            'load-soak-result.json',
            'load-soak-samples.ndjson',
            'errorLogReview',
            'errorLines',
            'unexpectedErrorLines',
            'leakMarkers',
            '"byUnit"',
            'redactedErrorMessagesByUnit',
            'allowlistedTransient',
            'allowlistedInformational',
            'productionReady":false',
        ):
            self.assertIn(value, workflow)

    def test_contract_never_treats_load_artifact_as_production_ready(self):
        content = HARNESS.read_text()
        self.assertNotIn('"productionReady": True', content)
        self.assertIn('"productionReady": False', content)


if __name__ == "__main__":
    unittest.main()
