"""Pareto tests for run_layer0.py: the false passes the second-opinion audit reproduced (C4).

The script reads its repo root from the working directory, so each case runs it as a subprocess
inside a throwaway repo, with stub tools first on PATH.
"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "run_layer0.py"
REPORT = '<coverage line-rate="{rate}"></coverage>'


class Layer0Test(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(self.enterContext(tempfile.TemporaryDirectory())).resolve()
        self.repo, self.tools = self.tmp / "repo", self.tmp / "bin"
        (self.repo / ".git").mkdir(parents=True)
        (self.repo / "pkg").mkdir()
        (self.repo / "pkg" / "__init__.py").write_text("x = 1\n")
        self.tools.mkdir()
        self.xml = self.repo / "docs" / "assessment" / "_coverage.xml"

    def stub(self, name: str, body: str) -> None:
        path = self.tools / name
        path.write_text("#!/bin/sh\n" + body + "\n")
        path.chmod(0o755)

    def run_gates(self, *args: str) -> tuple[int, str]:
        env = {"PATH": f"{self.tools}:/usr/bin:/bin", "HOME": str(self.tmp)}
        done = subprocess.run(
            [sys.executable, "-B", str(SCRIPT), *args], cwd=self.repo, env=env, capture_output=True, text=True
        )
        return done.returncode, done.stdout + done.stderr

    def machine(self) -> dict:
        return json.loads((self.repo / "docs" / "assessment" / "_machine.json").read_text())

    def test_a_tool_that_crashes_fails_its_gate(self) -> None:
        self.stub("ruff", "echo 'error: bad config' >&2; exit 2")
        self.stub("pip-audit", "echo 'network unreachable' >&2; exit 1")
        code, out = self.run_gates("--gates", "ruff,pip_audit")
        self.assertEqual(code, 1, out)
        self.assertEqual(self.machine()["failed"], ["pip_audit", "ruff"])
        self.assertEqual(self.machine()["result"], "fail")

    def test_failing_tests_fail_the_coverage_gate_and_an_old_report_is_never_reused(self) -> None:
        self.stub("pytest", f"mkdir -p {self.xml.parent}; echo '{REPORT.format(rate='0.90')}' > {self.xml}; exit 1")
        code, out = self.run_gates("--gates", "coverage")
        self.assertEqual(code, 1, out)
        self.assertIn("the tests did not pass", out)

        self.xml.parent.mkdir(parents=True, exist_ok=True)
        self.xml.write_text(REPORT.format(rate="0.99"))
        self.stub("pytest", "exit 0")  # passes but writes no report
        code, out = self.run_gates("--gates", "coverage", "--require-coverage")
        self.assertEqual(code, 1, out)
        self.assertNotIn("99.0", out)

    def test_a_skipped_gate_is_named_and_fails_under_strict(self) -> None:
        code, out = self.run_gates("--gates", "ruff")
        self.assertEqual(code, 0, out)
        self.assertIn("NOT CHECKED (skipped): ruff", out)
        code, out = self.run_gates("--gates", "ruff", "--strict")
        self.assertEqual(code, 1, out)

    def test_update_baseline_writes_only_what_it_measured_and_flags_a_loosening(self) -> None:
        self.stub("ruff", "echo '[]'; exit 0")
        self.run_gates("--gates", "ruff", "--update-baseline")
        path = self.repo / "docs" / "assessment" / "baselines.json"
        self.assertEqual(json.loads(path.read_text()), {"ruff_issues": 0})
        self.stub("ruff", "echo '[{}, {}]'; exit 1")
        code, out = self.run_gates("--gates", "ruff", "--update-baseline")
        self.assertIn("ruff_issues: 0 -> 2   LOOSENED", out)


    def test_no_tests_is_a_skip_and_the_report_lists_a_gate_once(self) -> None:
        self.stub("pytest", "exit 5")
        code, out = self.run_gates("--gates", "coverage")
        self.assertEqual(code, 0, out)
        self.assertIn("NOT CHECKED (skipped): coverage", out)
        code, out = self.run_gates("--gates", "coverage", "--require-coverage")
        self.assertEqual(code, 1, out)
        self.assertEqual((self.machine()["failed"], self.machine()["skipped"]), (["coverage"], []))


if __name__ == "__main__":
    unittest.main()
