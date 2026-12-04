import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "check-native-security-gate.py"
CI = ROOT / ".github" / "workflows" / "ci.yml"


class NativeSecurityGateContractTests(unittest.TestCase):
    def test_source_contract_covers_identity_and_container_boundaries(self):
        text = SCRIPT.read_text(encoding="utf-8")
        for marker in (
            "internal/control/api.go",
            "internal/dashboard/server.go",
            "internal/engine/docker.go",
            "ADMIN_ROUTE_MARKERS",
            "NODE_HEARTBEAT_ROUTE_MISSING",
            "PRIVILEGED_CONTAINER_ENABLED",
            "HOST_NETWORK_ENABLED",
        ):
            self.assertIn(marker, text)

    def test_gate_executes_dependency_and_negative_authorization_checks(self):
        script_text = SCRIPT.read_text(encoding="utf-8")
        ci_text = CI.read_text(encoding="utf-8")
        self.assertIn("scripts/check-native-security-gate.py", ci_text)
        self.assertIn('"go", "mod", "verify"', script_text)
        self.assertIn("./internal/control", script_text)
        self.assertIn("./internal/dashboard", script_text)
        self.assertIn("./internal/engine", script_text)
        self.assertIn("evidence/native-security-gate.json", ci_text)
        self.assertIn("evidence/go-mod-verify.txt", ci_text)
        self.assertIn("evidence/native-security-tests.txt", ci_text)
        self.assertLess(
            ci_text.index("go run golang.org/x/vuln/cmd/govulncheck@v1.9.0"),
            ci_text.index("scripts/check-native-security-gate.py"),
        )

    def test_external_output_path_is_reported_without_crashing(self):
        import importlib.util

        spec = importlib.util.spec_from_file_location("native_security_gate", SCRIPT)
        self.assertIsNotNone(spec)
        self.assertIsNotNone(spec.loader)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        root = ROOT.resolve()
        self.assertEqual(
            module.evidence_ref(root / "evidence" / "gate.txt", root),
            "evidence/gate.txt",
        )
        external = pathlib.Path("/tmp/werftkern-security-gate.txt")
        self.assertEqual(module.evidence_ref(external, root), external.as_posix())

    def test_gate_is_fail_closed_and_never_claims_production(self):
        text = SCRIPT.read_text(encoding="utf-8")
        self.assertIn('"productionReady": False', text)
        self.assertIn('"status": "passed" if not blockers else "blocked"', text)
        self.assertIn("GOVULNCHECK_EVIDENCE_MISSING", text)
        self.assertIn("not production evidence", text)


if __name__ == "__main__":
    unittest.main()
