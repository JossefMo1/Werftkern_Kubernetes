import hashlib
import json
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "ops"))
from werftops import upgrade
from werftops.common import Blocked, read_json, write_json


class ExplicitRollback(unittest.TestCase):
    def _journal(self, root, target, operation="a" * 32):
        journal = root / "journal.json"
        write_json(
            journal,
            {
                "format": "werftkern-host-update/v1",
                "id": operation,
                "clusterId": "c" * 32,
                "from": "0.2.0~dev3",
                "target": target,
                "phase": "completed-runtime-verified",
                "services": ["werftkern-control", "werftkern-agent"],
            },
        )
        (root / "config.backup").write_bytes(b"encrypted-pre-update-backup")
        return journal

    def test_rollback_transitions_to_runtime_qualification(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            config = root / "etc"
            config.mkdir()
            (config / "admin.json").write_text(json.dumps({"clusterId": "c" * 32}))
            (config / "admin.json").chmod(0o600)

            package = root / "rollback.deb"
            package.write_bytes(b"rollback-package")
            package_sha = hashlib.sha256(package.read_bytes()).hexdigest()
            target = {
                "format": "werftkern-release/v1",
                "version": "0.2.0-dev.4",
                "packageVersion": "0.2.0~dev4",
                "packageSha256": "a" * 64,
                "stateSchema": 2,
                "architecture": "amd64",
                "sources": ["0.2.0~dev3"],
            }
            rollback_manifest = {
                **target,
                "version": "0.2.0-dev.3",
                "packageVersion": "0.2.0~dev3",
                "packageSha256": package_sha,
                "sources": ["0.2.0~dev4"],
            }
            journal = self._journal(root, target)
            installed = ["0.2.0~dev4"]
            calls = []

            def runner(args, **kwargs):
                calls.append(args)
                if args[:3] == ["werft", "release", "verify"]:
                    return json.dumps(rollback_manifest).encode()
                if args[0] == "dpkg-query":
                    return installed[0].encode()
                if args[0] == "dpkg-deb":
                    return (
                        b"werftkern"
                        if args[-1] == "Package"
                        else rollback_manifest["packageVersion"].encode()
                    )
                if args[0] == "dpkg":
                    installed[0] = rollback_manifest["packageVersion"]
                if args[:3] == ["werft", "status", "--json"]:
                    return json.dumps({"clusterId": "c" * 32}).encode()
                return b"{}"

            with mock.patch.object(upgrade, "ROOT", root / "var"),                  mock.patch.object(upgrade, "CONFIG", config),                  mock.patch.object(upgrade, "host_preflight", lambda: None):
                result = upgrade.rollback(
                    journal,
                    package,
                    "manifest",
                    "signature",
                    "public-key",
                    "a" * 32,
                    runner,
                )

            self.assertEqual(result["phase"], "awaiting-runtime-qualification")
            self.assertEqual(result["from"], "0.2.0~dev4")
            self.assertEqual(
                result["recoveryTarget"]["packageVersion"], "0.2.0~dev3"
            )
            self.assertTrue(any(a[:3] == ["werft", "maintenance", "on"] for a in calls))
            self.assertTrue(any(a[:2] == ["systemctl", "stop"] for a in calls))
            self.assertTrue(any(a[0] == "dpkg" for a in calls))
            self.assertFalse(any(a[:3] == ["werft", "maintenance", "off"] for a in calls))
            persisted = read_json(journal, private=True)
            self.assertEqual(persisted["phase"], "awaiting-runtime-qualification")

    def test_rollback_rejects_wrong_current_version_before_mutation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            config = root / "etc"
            config.mkdir()
            (config / "admin.json").write_text(json.dumps({"clusterId": "c" * 32}))
            (config / "admin.json").chmod(0o600)
            package = root / "rollback.deb"
            package.write_bytes(b"rollback-package")
            target = {
                "format": "werftkern-release/v1",
                "version": "0.2.0-dev.4",
                "packageVersion": "0.2.0~dev4",
                "packageSha256": "a" * 64,
                "stateSchema": 2,
                "architecture": "amd64",
                "sources": ["0.2.0~dev3"],
            }
            journal = self._journal(root, target)
            calls = []

            def runner(args, **kwargs):
                calls.append(args)
                if args[0] == "dpkg-query":
                    return b"0.2.0~dev3"
                raise AssertionError(args)

            with mock.patch.object(upgrade, "CONFIG", config),                  mock.patch.object(upgrade, "host_preflight", lambda: None):
                with self.assertRaisesRegex(
                    Blocked, "^ROLLBACK_CURRENT_VERSION_NOT_TARGET$"
                ):
                    upgrade.rollback(
                        journal,
                        package,
                        "manifest",
                        "signature",
                        "public-key",
                        "a" * 32,
                        runner,
                    )

            self.assertEqual(calls, [["dpkg-query", "-W", "-f=" + "$" + "{Version}", "werftkern"]])
            self.assertFalse(any(a[:3] == ["werft", "maintenance", "on"] for a in calls))
            self.assertEqual(read_json(journal, private=True)["phase"], "completed-runtime-verified")


if __name__ == "__main__":
    unittest.main()
