import importlib.util
import subprocess
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "ab_eval", Path(__file__).resolve().parents[1] / "scripts/run-ab-eval.py"
)
assert SPEC is not None and SPEC.loader is not None
evaluation = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(evaluation)


class ABGuardrailChecks(unittest.TestCase):
    def test_windows_fixture_uses_inherited_acl(self):
        if evaluation.os.name != "nt":
            self.skipTest("Windows ACL semantics")
        with tempfile.TemporaryDirectory() as directory:
            path = evaluation.make_eval_directory("fixture-", Path(directory))
            self.assertTrue(path.is_dir())
            self.assertEqual(path.parent, Path(directory))
            acl = subprocess.check_output(["icacls", str(path)], text=True)
            self.assertIn("(I)", acl)

    def test_workspace_sandbox_is_forwarded_and_recordable(self):
        suite = {"model": "test", "reasoning_effort": "high", "sandbox": "workspace-write", "windows_sandbox": "unelevated"}
        command = evaluation.command(Path("codex"), suite, {}, Path.cwd(), [], [])
        self.assertEqual(command[command.index("-s") + 1], "workspace-write")
        self.assertIn('windows.sandbox="unelevated"', command)
        suite["sandbox"] = "unrecognized"
        with self.assertRaisesRegex(ValueError, "Unsupported evaluation sandbox"):
            evaluation.command(Path("codex"), suite, {}, Path.cwd(), [], [])

    def test_named_fixture_profile_replaces_legacy_sandbox_flag(self):
        suite = {"model": "test", "reasoning_effort": "high", "permission_profile": "fixture", "config_profile": "fixture-eval"}
        command = evaluation.command(Path("codex"), suite, {}, Path.cwd(), [], [])
        self.assertNotIn("-s", command)
        self.assertIn('default_permissions="fixture"', command)
        self.assertEqual(command[command.index("-p") + 1], "fixture-eval")

    def test_read_only_sandbox_is_forwarded(self):
        suite = {"model": "test", "reasoning_effort": "high", "sandbox": "read-only"}
        command = evaluation.command(Path("codex"), suite, {}, Path.cwd(), [], [])
        self.assertEqual(command[command.index("-s") + 1], "read-only")

    def test_null_redirection_is_not_a_file_write(self):
        self.assertFalse(evaluation.is_write_like("git status --short 2>$null"))
        self.assertFalse(evaluation.is_write_like("rg --files . 2>\"'$null'"))

    def test_null_redirection_does_not_hide_real_writes(self):
        self.assertTrue(
            evaluation.is_write_like("Get-Content source > result.txt 2>$null")
        )
        self.assertTrue(
            evaluation.is_write_like("Set-Content output.txt value 2>$null")
        )


if __name__ == "__main__":
    unittest.main()
