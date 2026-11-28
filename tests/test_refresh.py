"""Tests for scripts/refresh.sh, run against a stub `claude` so nothing touches the network."""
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
        self.assertEqual(argv[argv.index("--allowedTools") + 1], "WebSearch,WebFetch,Read")
        denied = argv[argv.index("--disallowedTools") + 1].split(",")
        for tool in ("Write", "Edit", "MultiEdit", "NotebookEdit", "Bash"):
            self.assertIn(tool, denied)
        patches = list((self.root / "updates").glob("*/landscape.patch.md"))
        self.assertEqual(len(patches), 1)
        self.assertIn("verdict: UNCHANGED", patches[0].read_text(encoding="utf-8"))

    def test_references_are_never_modified(self):
        for extra in sorted((self.root / "references").glob("*.md"))[2:]:  # keep the run short
            extra.unlink()
        before = {p.name: p.read_bytes() for p in (self.root / "references").glob("*.md")}
        self.run_refresh("--all")
        after = {p.name: p.read_bytes() for p in (self.root / "references").glob("*.md")}
        self.assertEqual(before, after)

    def test_prompt_placeholders_are_substituted_literally(self):
        # The repo path contains '&' and '|', which are sed replacement metacharacters.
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


if __name__ == "__main__":
    unittest.main()
