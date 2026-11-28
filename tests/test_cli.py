"""Behavioral regressions using only the standard library and disposable Git repos."""

from contextlib import redirect_stderr, redirect_stdout
import io
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from jae_cli import main as cli


class CLITests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="jae-test-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "project"

    def invoke(self, *args, expected=0):
        output = io.StringIO()
        with redirect_stdout(output), redirect_stderr(output):
            code = cli.main([*args, "--target", str(self.root)])
        self.assertEqual(expected, code, output.getvalue())
        return output.getvalue()

    def init(self, *args):
        return self.invoke("init", *args)

    def load_queue(self):
        return json.loads((self.root / ".jae/board/04-TASKS-QUEUE.json").read_text(encoding="utf-8"))

    def save_queue(self, data):
        (self.root / ".jae/board/04-TASKS-QUEUE.json").write_text(cli.dump(data), encoding="utf-8")

    def approve(self, data):
        data["audit"]["status"] = "complete"
        data["gates"]["architecture"].update(
            status="approved", approved_by="Test reviewer", approved_at="2026-11-28T00:00:00Z",
            evidence="Synthetic test approval", revision="test-rfc-1",
        )

    def freeze(self, data):
        self.approve(data)
        data["contracts"]["status"] = "frozen"
        for wave in data["waves"]:
            task = wave["tasks"][0]
            task["owned_paths"] = [f"src/{wave['id'].lower()}/"]
            task["contract_refs"] = ["03-CONTRACTS.md#api-001"]

    def pass_wave(self, wave):
        for task in wave["tasks"]:
            task["status"] = "done"
        wave["verification"]["status"] = "passed"
        for check in wave["verification"]["checks"].values():
            check.update(status="passed", evidence="Synthetic test evidence")

    def test_end_to_end_and_arabic_rendering(self):
        self.init("--profile", "generic,nextjs-supabase", "--lang", "ar", "--tools", "codex,antigravity")
        self.invoke("doctor")
        self.assertIn("Phase: 1", self.invoke("status"))
        self.invoke("update")
        prompt = self.invoke("session", "--agent", "01", "--phase", "1", "--run", "print")
        self.assertIn("CTO Orchestrator", prompt)
        self.assertIn("Next.js App Router", prompt)
        for name in cli.BOARDS:
            content = (self.root / ".jae/board" / name).read_text(encoding="utf-8")
            self.assertNotIn("{{", content)
            self.assertTrue(any("\u0600" <= c <= "\u06ff" for c in content), name)
        self.assertTrue((self.root / ".agent/workflows/01-jae-audit.md").is_file())
        self.assertTrue((self.root / "AGENTS.md").is_file())

    def test_init_and_update_preserve_board_bytes(self):
        self.init()
        report = self.root / ".jae/board/00-PROJECT-XRAY.md"
        report.write_bytes(b"Human evidence\r\nDo not replace.\r\n")
        before = {p.name: p.read_bytes() for p in report.parent.iterdir()}
        self.init()
        self.invoke("update")
        self.assertEqual(before, {p.name: p.read_bytes() for p in report.parent.iterdir()})
        self.init("--force")
        self.assertNotEqual(before[report.name], report.read_bytes())

    def test_preserve_custom_instructions_and_single_marker_block(self):
        self.root.mkdir()
        agents = self.root / "AGENTS.md"
        agents.write_text("# Local rules\nKeep this text.\n", encoding="utf-8")
        self.init()
        agents.write_text(agents.read_text(encoding="utf-8") + "\n# After block\nKeep this too.\n", encoding="utf-8")
        self.invoke("update")
        self.invoke("update")
        content = agents.read_text(encoding="utf-8")
        self.assertTrue(content.startswith("# Local rules\nKeep this text."))
        self.assertTrue(content.endswith("# After block\nKeep this too.\n"))
        self.assertEqual(1, content.count(cli.START))

    def test_malformed_markers_abort_before_managed_writes(self):
        self.root.mkdir()
        (self.root / "AGENTS.md").write_text(cli.START, encoding="utf-8")
        self.invoke("init", expected=1)
        self.assertFalse((self.root / ".jae").exists())

    def test_settings_retained_and_english_configuration(self):
        self.init("--profile", "python-backend", "--lang", "en", "--tools", "codex")
        self.init()
        data = cli.manifest(self.root)
        self.assertEqual(["python-backend"], data["profiles"])
        self.assertEqual("en", data["report_language"])
        self.assertEqual(["codex"], data["tools"])
        self.assertFalse((self.root / ".agent").exists())

    def test_invalid_profile_and_manifest_traversal(self):
        self.invoke("init", "--profile", "../outside", expected=1)
        self.assertFalse(self.root.exists())
        self.init()
        path = self.root / ".jae/manifest.json"
        data = cli.manifest(self.root)
        data["profiles"] = ["../../outside"]
        path.write_text(cli.dump(data), encoding="utf-8")
        self.invoke("update", expected=1)
        self.invoke("doctor", expected=1)

    def test_doctor_missing_agent_and_adapter(self):
        self.init()
        (self.root / ".jae/core/agents/06-devops-integration.md").unlink()
        (self.root / ".agent/workflows/05-jae-qa-signoff.md").unlink()
        output = self.invoke("doctor", expected=1)
        self.assertIn("FAIL .jae/core/agents/06", output)
        self.assertIn("FAIL .agent/workflows/05", output)

    def test_secret_redaction_and_session_refusal(self):
        self.init()
        synthetic = "ghp_" + "X" * 36
        (self.root / ".jae/board/00-PROJECT-XRAY.md").write_text(synthetic, encoding="utf-8")
        output = self.invoke("doctor", expected=1)
        output += self.invoke("session", "--agent", "01", "--phase", "1", expected=1)
        self.assertNotIn(synthetic, output)

    def test_real_environment_files_flagged_without_reading(self):
        self.init()
        secret_file = self.root / ".jae/.env"
        secret_file.write_text("synthetic", encoding="utf-8")
        original = cli.read

        def guarded_read(path):
            self.assertNotEqual(secret_file, path, "Real environment files must not be opened")
            return original(path)

        with patch.object(cli, "read", guarded_read):
            self.invoke("doctor", expected=1)

    def test_invalid_queue_and_incomplete_gate_fail_cleanly(self):
        self.init()
        path = self.root / ".jae/board/04-TASKS-QUEUE.json"
        path.write_text("{broken", encoding="utf-8")
        self.invoke("status", expected=1)
        self.invoke("doctor", expected=1)
        self.init("--force")
        data = self.load_queue()
        data["gates"]["architecture"]["status"] = "approved"
        self.save_queue(data)
        self.invoke("session", "--agent", "02", "--phase", "3", expected=1)

    def test_phase_approval_and_contract_guards(self):
        self.init()
        self.invoke("session", "--agent", "01", "--phase", "2", expected=1)
        data = self.load_queue()
        data["audit"]["status"] = "complete"
        self.save_queue(data)
        self.invoke("session", "--agent", "01", "--phase", "2")
        self.invoke("session", "--agent", "02", "--phase", "3", expected=1)
        self.approve(data)
        self.save_queue(data)
        self.invoke("session", "--agent", "02", "--phase", "3")
        self.invoke("session", "--agent", "03", "--phase", "4", "--wave", "A", expected=1)

    def test_frozen_ownership_overlap_and_traversal(self):
        self.init()
        data = self.load_queue()
        self.freeze(data)
        data["waves"][1]["tasks"][0]["owned_paths"] = ["src/a/nested.py"]
        self.save_queue(data)
        self.invoke("doctor", expected=1)
        data["waves"][1]["tasks"][0]["owned_paths"] = ["../escape"]
        self.save_queue(data)
        self.invoke("doctor", expected=1)

    def test_wave_order_assignment_and_signoff(self):
        self.init()
        data = self.load_queue()
        self.freeze(data)
        self.save_queue(data)
        self.invoke("session", "--agent", "03", "--phase", "4", "--wave", "A")
        self.invoke("session", "--agent", "04", "--phase", "4", "--wave", "A", expected=1)
        self.invoke("session", "--agent", "03", "--phase", "4", "--wave", "B", expected=1)
        self.invoke("session", "--agent", "05", "--phase", "5", expected=1)
        for wave in data["waves"]:
            self.pass_wave(wave)
        self.save_queue(data)
        self.invoke("session", "--agent", "05", "--phase", "5")
        data["waves"][0]["verification"]["checks"]["tests"]["evidence"] = ""
        self.save_queue(data)
        self.invoke("doctor", expected=1)

    def test_print_does_not_invoke_codex(self):
        self.init()
        with patch.object(cli.subprocess, "run", wraps=cli.subprocess.run) as run:
            self.invoke("session", "--agent", "cto-orchestrator", "--phase", "1")
            self.assertFalse(any("codex" in str(call.args[0][0]) for call in run.call_args_list))

    def test_codex_prompt_sent_over_stdin_without_bypass_flags(self):
        self.init()
        original = shutil.which

        def which(name):
            return "codex-test" if name == "codex" else original(name)

        original_run = subprocess.run
        captured = []

        def run(command, **kwargs):
            if command[0] == "codex-test":
                captured.append((command, kwargs))
                return subprocess.CompletedProcess(command, 0)
            return original_run(command, **kwargs)

        with patch.object(cli.shutil, "which", which), patch.object(cli.subprocess, "run", run):
            self.invoke("session", "--agent", "01", "--phase", "1", "--run", "codex")
        self.assertEqual(["codex-test", "exec", "-"], captured[0][0])
        self.assertIn("JAE ROLE-SCOPED SESSION", captured[0][1]["input"])
        self.assertEqual(self.root, captured[0][1]["cwd"])

    def test_json_template_escaping(self):
        rendered = cli.render('{"name": "{{PROJECT_NAME}}"}', {"PROJECT_NAME": 'name"\\line'}, True)
        self.assertEqual('name"\\line', json.loads(rendered)["name"])

    def test_installed_namespace_asset_discovery(self):
        source = cli.assets()
        spec = SimpleNamespace(submodule_search_locations=[str(source)])
        with patch.object(cli, "__file__", str(self.root / "site-packages/jae_cli/main.py")):
            with patch("importlib.util.find_spec", return_value=spec):
                self.assertEqual(source, cli.assets())

    def test_staged_write_rolls_back_on_replace_failure(self):
        self.root.mkdir()
        first, second = self.root / "first", self.root / "second"
        first.write_text("original", encoding="utf-8")
        original = cli.os.replace
        count = 0

        def replace(source, target):
            nonlocal count
            count += 1
            if count == 2:
                raise OSError("Synthetic write failure")
            return original(source, target)

        with patch.object(cli.os, "replace", replace), self.assertRaises(OSError):
            cli.write_batch({first: "changed", second: "created"})
        self.assertEqual("original", first.read_text(encoding="utf-8"))
        self.assertFalse(second.exists())
        self.assertEqual([first], list(self.root.iterdir()))

    @unittest.skipUnless(shutil.which("git"), "Git is required")
    def test_real_worktree_isolation_and_collision(self):
        self.root.mkdir()
        cli.git(self.root, "init", "-b", "main")
        self.init()
        cli.git(self.root, "add", ".")
        cli.git(self.root, "-c", "user.name=JAE Test", "-c", "user.email=test@example.invalid", "commit", "-m", "Initialize test project")
        self.invoke("session", "--agent", "01", "--phase", "1", "--worktree")
        path = self.root / ".jae-worktrees/phase-1-01"
        self.addCleanup(lambda: cli.git(self.root, "worktree", "remove", "--force", str(path), check=False))
        self.assertTrue((path / ".jae/manifest.json").is_file())
        self.assertEqual("jae/phase-1-01", cli.branch(path))
        self.assertEqual("main", cli.branch(self.root))
        self.assertEqual("", cli.git(self.root, "status", "--porcelain").stdout.strip())
        self.invoke("session", "--agent", "01", "--phase", "1", "--worktree", expected=1)

    @unittest.skipUnless(shutil.which("git"), "Git is required")
    def test_negated_gitignore_rule_detected(self):
        self.root.mkdir()
        cli.git(self.root, "init", "-b", "main")
        self.init()
        (self.root / ".gitignore").write_text(".jae-worktrees/\n!.jae-worktrees/\n", encoding="utf-8")
        self.invoke("doctor", expected=1)


if __name__ == "__main__":
    unittest.main()
