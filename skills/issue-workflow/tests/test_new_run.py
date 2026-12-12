"""Pareto tests for new_run.py: where the record may be written and what may go into it."""
import io
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import new_run  # noqa: E402


class NewRunTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(self.enterContext(tempfile.TemporaryDirectory())).resolve()
        self.project = self.tmp / "docs-folder"
        (self.project / ".claude").mkdir(parents=True)
        (self.tmp / "code").mkdir()

    def start(self, overlay, *extra):
        (self.project / ".claude" / "issue-workflow.toml").write_text(overlay)
        out = io.StringIO()
        with redirect_stdout(out), redirect_stderr(out):
            code = new_run.main(["--id", "T1", "--mode", "ship", "--tier", "T1", "--project-dir", str(self.project), *extra])
        return code, out.getvalue()

    def test_a_repository_beside_the_project_is_fine_and_the_record_stays_inside(self):
        code, out = self.start('project = "p"\nrepo_dir = "../code"\n')
        self.assertEqual(code, 0, out)
        self.assertTrue((self.project / "docs" / "issue-runs" / "T1.md").is_file())

    def test_the_record_cannot_be_written_outside_the_project_or_carry_a_marker(self):
        code, out = self.start(f'project = "p"\n[run_record]\ndir = "{self.tmp / "elsewhere"}"\n')
        self.assertEqual(code, 2, out)
        self.assertFalse((self.tmp / "elsewhere").exists())
        code, out = self.start('project = "p"\n', "--tracker-ref", '<!-- evidence: cmd="true" -->')
        self.assertEqual(code, 2, out)


if __name__ == "__main__":
    unittest.main()
