"""Tests for scripts/refresh.sh, run against a stub `claude` so nothing touches the network."""
import json
import os
import shutil
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
BASH = shutil.which("bash")

STUB = """#!/usr/bin/env bash
printf '%s\\n' "$@" > "$STUB_LOG.$$"
pwd > "${STUB_LOG}_cwd.$$"
printf 'verdict: UNCHANGED\\n'
"""


@unittest.skipUnless(BASH, "bash not available")
class RefreshScriptTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="refresh test&"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.root = self.tmp / "repo"
        for sub in ("scripts", "references", "prompts"):
            shutil.copytree(REPO / sub, self.root / sub)
        self.bin = self.tmp / "bin"
        self.bin.mkdir()
        stub = self.bin / "claude"
        stub.write_text(STUB, encoding="utf-8", newline="\n")
        stub.chmod(stub.stat().st_mode | stat.S_IEXEC)
        self.log = self.tmp / "calls"

    def run_refresh(self, *args, path=None):
        env = dict(os.environ)
        env["STUB_LOG"] = str(self.log).replace("\\", "/")
        env["PATH"] = path if path is not None else f"{self.bin.as_posix()}{os.pathsep}{env['PATH']}"
        return subprocess.run(
            [BASH, "scripts/refresh.sh", *args],
            cwd=self.root, env=env, capture_output=True, text=True, timeout=1500, stdin=subprocess.DEVNULL,
        )

    def calls(self):
        return sorted(self.tmp.glob("calls.*"))

    def test_valid_file_runs_read_only_and_writes_patch(self):
        r = self.run_refresh("--file", "landscape.md")
        self.assertEqual(r.returncode, 0, r.stderr)
        calls = self.calls()
        self.assertEqual(len(calls), 1)
        argv = calls[0].read_text(encoding="utf-8").splitlines()
        self.assertEqual(argv[argv.index("--permission-mode") + 1], "dontAsk")
        self.assertNotIn("bypassPermissions", argv)
        self.assertEqual(argv[argv.index("--tools") + 1], "Read,WebFetch,WebSearch")
        # No bare Read: reads outside the working folder must stay denied in dontAsk mode.
        self.assertEqual(argv[argv.index("--allowedTools") + 1], "WebSearch,WebFetch")
        denied = argv[argv.index("--disallowedTools") + 1].split(",")
        for tool in ("Write", "Edit", "NotebookEdit", "Bash", "mcp__*"):
            self.assertIn(tool, denied)
        # Claude Code has no MultiEdit tool; denying it only logs "matches no known tool".
        self.assertNotIn("MultiEdit", denied)
        # A Read of anything under .git is denied through the flags.
        self.assertIn("Read(./.git/**)", denied)
        settings = json.loads(argv[argv.index("--settings") + 1])
        self.assertIs(settings["permissions"]["blockReadsOutsideWorkingDirectories"], True)
        self.assertIs(settings["disableAllHooks"], True)
        self.assertEqual(argv[argv.index("--setting-sources") + 1], "user")
        self.assertIn("--no-session-persistence", argv)
        self.assertNotIn("--bare", argv)
        patches = list((self.root / "updates").glob("*/landscape.patch.md"))
        self.assertEqual(len(patches), 1)
        self.assertIn("verdict: UNCHANGED", patches[0].read_text(encoding="utf-8"))

    def test_claude_runs_from_repo_root_whatever_the_start_folder(self):
        elsewhere = self.tmp / "elsewhere"
        elsewhere.mkdir()
        env = dict(os.environ)
        env["STUB_LOG"] = str(self.log).replace("\\", "/")
        env["PATH"] = f"{self.bin.as_posix()}{os.pathsep}{env['PATH']}"
        script = (self.root / "scripts" / "refresh.sh").as_posix()
        r = subprocess.run(
            [BASH, script, "--file", "landscape.md"],
            cwd=elsewhere, env=env, capture_output=True, text=True, timeout=1500, stdin=subprocess.DEVNULL,
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        cwds = list(self.tmp.glob("calls_cwd.*"))
        self.assertEqual(len(cwds), 1)
        self.assertTrue(cwds[0].read_text(encoding="utf-8").strip().endswith("/repo"))

    def test_prompt_placeholders_are_substituted_literally(self):
        # The repo path contains '&', which is a sed replacement metacharacter.
        self.run_refresh("--file", "landscape.md")
        prompt = self.calls()[0].read_text(encoding="utf-8")
        self.assertIn("references/landscape.md", prompt)
        self.assertIn("refresh test&", prompt)
        self.assertNotIn("{{", prompt)

    def test_invalid_names_are_skipped_without_calling_claude(self):
        for bad in ("../README.md", "a b.md", "x|y.md", "x.txt", "$(id).md"):
            with self.subTest(name=bad):
                r = self.run_refresh("--file", bad)
                self.assertIn("invalid file name", r.stderr)
                self.assertEqual(self.calls(), [])

    def test_missing_valid_name_is_skipped(self):
        r = self.run_refresh("--file", "nope.md")
        self.assertIn("no such file", r.stderr)
        self.assertEqual(self.calls(), [])

    def test_dry_run_does_not_call_claude(self):
        r = self.run_refresh("--dry-run")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.calls(), [])
        self.assertFalse((self.root / "updates").exists())

    def test_file_without_argument_prints_usage_and_exits_2(self):
        r = self.run_refresh("--file")
        self.assertEqual(r.returncode, 2)
        self.assertIn("--file needs", r.stderr)
        self.assertEqual(self.calls(), [])

    def test_unknown_argument_exits_2(self):
        r = self.run_refresh("--bogus")
        self.assertEqual(r.returncode, 2)
        self.assertIn("unknown arg", r.stderr)

    def test_help_exits_0_and_documents_modes(self):
        r = self.run_refresh("--help")
        self.assertEqual(r.returncode, 0)
        self.assertIn("--dry-run", r.stdout)

    def test_missing_claude_exits_2(self):
        r = self.run_refresh("--all", path="/usr/bin:/bin")
        if shutil.which("claude", path="/usr/bin:/bin"):
            self.skipTest("claude present in system PATH")
        self.assertEqual(r.returncode, 2)
        self.assertIn("not on PATH", r.stderr)


class WorkflowLogCheckTests(unittest.TestCase):
    """Static checks on the dry-run log scan in the refresh workflow (no bash needed)."""

    def test_unknown_tool_deny_rule_warning_is_fatal(self):
        wf = (REPO / ".github" / "workflows" / "reference-staleness.yml").read_text(encoding="utf-8")
        scan = next(line for line in wf.splitlines() if "grep -H -n -i -E" in line)
        self.assertIn("matches no", scan)
        self.assertNotIn("matches no tool' warning is only shown", wf)

    def test_apply_log_is_kept_out_of_the_claude_log_scan(self):
        wf = (REPO / ".github" / "workflows" / "reference-staleness.yml").read_text(encoding="utf-8")
        self.assertIn('[[ "$f" == */apply.log ]] && continue', wf)
        # updates/ (which holds apply.log) is staged for the refresh PR.
        self.assertIn("git add references/ updates/", wf)

    def test_apply_step_output_runs_under_stop_commands(self):
        wf = (REPO / ".github" / "workflows" / "reference-staleness.yml").read_text(encoding="utf-8")
        step = wf.split("- name: Apply patches", 1)[1].split("- name:", 1)[0]
        self.assertIn('echo "::stop-commands::$STOP"', step)
        self.assertIn("python3 scripts/apply_patches.py", step)
        self.assertIn('echo "::$STOP::"', step)

    def test_trufflehog_image_is_pinned(self):
        wf = (REPO / ".github" / "workflows" / "verify.yml").read_text(encoding="utf-8")
        step = wf.split("trufflesecurity/trufflehog@", 1)[1]
        self.assertRegex(step.split("\n", 1)[0], r"^[0-9a-f]{40} ")
        self.assertRegex(step, r"version: 3\.100\.1@sha256:[0-9a-f]{64}")

    def test_verify_job_runs_apply_patch_unit_tests(self):
        wf = (REPO / ".github" / "workflows" / "verify.yml").read_text(encoding="utf-8")
        self.assertIn('python3 -m unittest discover -s tests -p "test_apply_patches.py"', wf)

    def test_prompt_asks_for_whole_single_lines_and_note_field(self):
        prompt = (REPO / "prompts" / "refresh.md").read_text(encoding="utf-8")
        self.assertIn("- was: <one whole line of the file, copied exactly", prompt)
        self.assertIn("- now: <the complete replacement for that same line, item or cell, on ONE line", prompt)
        self.assertIn("- note: <optional: anything you want the reviewer to know about this change>", prompt)
        self.assertIn("Use one `###` block per changed line, with exactly one `was:` and one `now:`.", prompt)


if __name__ == "__main__":
    unittest.main()
