import pathlib
import unittest


ROOT = pathlib.Path(__file__).parents[2]
WORKFLOW = ROOT / ".github" / "workflows" / "ci.yml"


class PackageSetupSmokeContractTests(unittest.TestCase):
    def test_installed_package_runs_real_single_host_setup_preflight(self):
        workflow = WORKFLOW.read_text()

        required = (
            "sudo env WERFT_DISPOSABLE_VM=1 timeout 180s werft setup",
            "--name package-smoke",
            "--address 127.0.0.1",
            "werftkern-etcd.service werftkern-control.service werftkern-agent.service",
            "sudo werft health --all --json",
            "sudo werft status --json",
            "control-pki etcd-pki etcd-client-pki agent-pki",
            "root:wk-runtime:750",
            "wk-runtime:wk-runtime:600",
            "restart_and_wait",
            "wait_for_health",
            "wait_for_status",
            '"controllers",',
            '"clusterId"', 
            "systemctl restart",
            "health-after-restart.json",
            "status-after-restart.json",
            "docker.service",
            "docker info --format",
            "docker-server-version.txt",
            'test -f "$key_path"',
            '"dockerEngine": "passed"',
            "negative secret access: denied as expected",
            '"serviceRestartRecovery": "passed"',
            '"negativeSecretAccess": "denied-as-expected"',
            "werftkern/package-setup-smoke/v1",
            "fresh-runner-package-preflight-only; not immutable RC production evidence",
            '"rootOwnedPkiParents": "passed"',
            '"productionReady": False',
            "evidence/package-setup-smoke/",
        )
        for marker in required:
            with self.subTest(marker=marker):
                self.assertIn(marker, workflow)

    def test_preflight_cannot_be_confused_with_tag_bound_live_gate(self):
        workflow = WORKFLOW.read_text()
        start = workflow.index("      - name: Smoke-test native package after apt installation")
        end = workflow.index(
            "      - name: Actual previous verifier authenticates target package",
            start,
        )
        step = workflow[start:end]

        self.assertIn("fresh-runner preflight only", step)
        self.assertIn("not immutable RC production evidence", step)
        self.assertNotIn('"productionReady": True', step)
        self.assertNotIn("refs/tags/v0.2.0-rc.", step)


if __name__ == "__main__":
    unittest.main()
