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
        text = CI.read_text(encoding="utf-8")
        self.assertIn("scripts/check-native-security-gate.py", text)
        self.assertIn("go mod verify", text)
        self.assertIn("./internal/control", text)
        self.assertIn("./internal/dashboard", text)
        self.assertIn("./internal/engine", text)
        self.assertIn("evidence/native-security-gate.json", text)
        self.assertIn("evidence/go-mod-verify.txt", text)
        self.assertIn("evidence/native-security-tests.txt", text)
        self.assertLess(
            text.index("go run golang.org/x/vuln/cmd/govulncheck@v1.9.0"),
            text.index("scripts/check-native-security-gate.py"),
        )

    def test_gate_is_fail_closed_and_never_claims_production(self):
        text = SCRIPT.read_text(encoding="utf-8")
        self.assertIn('"productionReady": False', text)
        self.assertIn('"status": "passed" if not blockers else "blocked"', text)
        self.assertIn("GOVULNCHECK_EVIDENCE_MISSING", text)
        self.assertIn("not production evidence", text)


if __name__ == "__main__":
    unittest.main()
