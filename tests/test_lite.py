"""Lite test suite. Run: python3 -m unittest discover -s tests -v"""
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from agentcost.cli import main  # noqa: E402
from agentcost.context_audit import audit, parse_frontmatter  # noqa: E402
from agentcost.pricing import load_prices  # noqa: E402
from agentcost.tokens import estimate_tokens  # noqa: E402

REPO = os.path.join(ROOT, "examples", "sample_repo")


def run_cli(*args):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = main(list(args))
    return code, out.getvalue(), err.getvalue()


class TestLite(unittest.TestCase):
    def test_estimator(self):
        self.assertEqual(estimate_tokens(""), 0)
        self.assertGreater(estimate_tokens("hello world " * 10), estimate_tokens("hello world") * 8)

    def test_prices(self):
        t = load_prices()
        self.assertEqual(t.resolve("sonnet")[2], "alias")
        self.assertEqual(t.resolve("claude-opus-4-8")[0], "claude-opus-4-5")

    def test_frontmatter(self):
        meta, body = parse_frontmatter("---\nalwaysApply: true\n---\nbody")
        self.assertEqual(meta["alwaysApply"], "true")

    def test_scopes(self):
        files = {f["file"]: f for f in audit(REPO)["files"]}
        self.assertEqual(files[".cursor/rules/global.mdc"]["scope"], "always")
        self.assertEqual(files[".cursor/rules/sql.mdc"]["scope"], "scoped")
        self.assertEqual(files[".claude/skills/release-notes/SKILL.md"]["scope"], "on-demand")

    def test_flags_and_redaction(self):
        rep = audit(REPO)
        c = next(f for f in rep["files"] if f["file"] == "CLAUDE.md")
        self.assertTrue(any("tokens" in f for f in c["flags"]))
        self.assertEqual(len(c["duplicates"]), 1)
        self.assertEqual(len(c["secrets"]), 1)
        self.assertNotIn("EXAMPLENOTREALKEY", json.dumps(rep))

    def test_ci_gate(self):
        self.assertEqual(run_cli("audit", REPO, "--max-tokens", "1000")[0], 1)
        self.assertEqual(run_cli("audit", REPO, "--max-tokens", "100000")[0], 0)

    def test_json_output(self):
        code, out, _ = run_cli("audit", REPO, "--json")
        self.assertEqual(code, 0)
        self.assertIn("always_loaded_tokens", json.loads(out))

    def test_empty_dir(self):
        with tempfile.TemporaryDirectory() as d:
            code, out, _ = run_cli("audit", d)
            self.assertEqual(code, 0)
            self.assertIn("No agent instruction files", out)

    def test_module_entrypoint(self):
        r = subprocess.run([sys.executable, "-m", "agentcost", "--version"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)

    def test_offline(self):
        for f in os.listdir(os.path.join(ROOT, "agentcost")):
            if f.endswith(".py"):
                with open(os.path.join(ROOT, "agentcost", f), encoding="utf-8") as fh:
                    src = fh.read()
                for bad in ("import requests", "urllib.request", "http.client", "socket"):
                    self.assertNotIn(bad, src)


if __name__ == "__main__":
    unittest.main()
