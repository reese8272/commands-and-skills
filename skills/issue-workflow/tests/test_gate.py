"""Pareto tests for gate.py: one happy path per shape, the load-bearing failure rules, and --verify."""
import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import gate  # noqa: E402

FX = HERE / "fixtures"


def run(*argv):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = gate.main(list(argv))
    return code, buf.getvalue()


class OverlayTests(unittest.TestCase):
    def test_valid_overlays_pass(self):
        for name in ("trunk.toml", "two_stage.toml"):
            code, out = run("overlay", str(FX / name))
            self.assertEqual(code, 0, out)

    def test_invalid_overlay_names_each_problem(self):
        code, out = run("overlay", str(FX / "invalid.toml"))
        self.assertEqual(code, 1)
        for needle in ("unknown key 'shipmodel'", "ship_model must be one of", "missing required key 'verify'"):
            self.assertIn(needle, out)


class RecordTests(unittest.TestCase):
    def test_single_stage_passes_with_verify_and_metrics(self):
        code, out = run("run", str(FX / "single_stage_pass.md"), "--overlay", str(FX / "trunk.toml"),
                        "--verify", "--metrics", "--cwd", str(HERE.parent))
        self.assertEqual(code, 0, out)
        self.assertIn("gate: PASS", out)
        self.assertIn("lead time (run start -> shipped): 2:10:00", out)

    def test_two_stage_promotion_passes(self):
        code, out = run("run", str(FX / "two_stage_pass.md"), "--overlay", str(FX / "two_stage.toml"), "--metrics")
        self.assertEqual(code, 0, out)
        self.assertIn("deploy hellodemo.app", out)

    def test_two_stage_fails_without_promotion_pr(self):
        text = (FX / "two_stage_pass.md").read_text()
        text = "\n".join(line for line in text.splitlines() if "n=192" not in line)
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
            f.write(text)
        code, out = run("run", f.name, "--overlay", str(FX / "two_stage.toml"))
        self.assertEqual(code, 1)
        self.assertIn("no merged pr: marker with base=main", out)

    def test_reopened_phase_passes(self):
        code, out = run("run", str(FX / "reopened_pass.md"), "--overlay", str(FX / "trunk.toml"), "--metrics")
        self.assertEqual(code, 0, out)
        self.assertIn("phase reopens: 1", out)
        self.assertIn("CI reruns: 1", out)

    def test_missing_evidence_fails(self):
        code, out = run("run", str(FX / "missing_evidence.md"), "--overlay", str(FX / "trunk.toml"))
        self.assertEqual(code, 1)
        self.assertIn("no evidence marker on checked line", out)

    def test_t2_note_only_evidence_fails(self):
        code, out = run("run", str(FX / "t2_note_only.md"), "--overlay", str(FX / "two_stage.toml"))
        self.assertEqual(code, 1)
        self.assertIn("note-only evidence", out)

    def test_ci_head_mismatch_fails(self):
        code, out = run("run", str(FX / "ci_head_mismatch.md"), "--overlay", str(FX / "trunk.toml"))
        self.assertEqual(code, 1)
        self.assertIn("CI did not run on the final SHA", out)

    def test_redeploy_attempt2_passes_and_reports_rollback(self):
        code, out = run("run", str(FX / "redeploy_attempt2.md"), "--overlay", str(FX / "trunk.toml"), "--metrics")
        self.assertEqual(code, 0, out)
        self.assertIn("rollback/redeploy occurred: yes", out)

    def test_verify_catches_lying_cmd_evidence(self):
        text = (FX / "single_stage_pass.md").read_text().replace('cmd="true" exit=0', 'cmd="false" exit=0', 1)
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
            f.write(text)
        code, out = run("run", f.name, "--overlay", str(FX / "trunk.toml"), "--verify", "--cwd", str(HERE.parent))
        self.assertEqual(code, 1)
        self.assertIn("`false` exit 1 (recorded 0)", out)

    def test_incomplete_record_is_pending_not_fail(self):
        text = "\n".join((FX / "single_stage_pass.md").read_text().splitlines()[:7])
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
            f.write(text)
        code, out = run("run", f.name, "--overlay", str(FX / "trunk.toml"))
        self.assertEqual(code, 1)
        self.assertIn("gate: INCOMPLETE", out)
        self.assertIn("pending [1, 2, 3, 4, 5, 6, 7]", out)


    def test_audit_findings_stay_fixed(self):
        base = (FX / "single_stage_pass.md").read_text()
        overlay = ["--overlay", str(FX / "trunk.toml")]

        def gate_on(text, *extra):
            with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
                f.write(text)
            return run("run", f.name, *overlay, *extra)

        with tempfile.TemporaryDirectory() as tmp:
            ran = Path(tmp) / "ran"
            loose = f'\n```\n<!-- evidence: cmd="touch {ran}" -->\n```\n- [ ] open <!-- evidence: cmd="touch {ran}" -->\n'
            code, out = gate_on(base + loose, "--verify", "--cwd", str(HERE.parent))
            self.assertEqual(code, 0, out)
            self.assertFalse(ran.exists())  # a marker in a code fence or on an open item is never run
        code, out = gate_on(base.replace('<!-- evidence: note="single commit, revert is clean" -->', "<!-- evidence: -->"))
        self.assertIn("no evidence marker", out)  # an empty marker is not evidence
        code, out = gate_on(base.replace("merged=bbbbbbbbb", "merged=no"))
        self.assertEqual(code, 1)  # merged=no is not merged
        old = "<!-- pr: n=7 base=main merged=yes ci=failure -->\n<!-- pr: n=7 base=dev head=a ci_head=a ci=success merged=b -->"
        code, out = gate_on(base.replace(base.splitlines()[21], old))
        self.assertIn("no merged pr: marker with base=main", out)  # a superseded pr line does not count
        code, out = gate_on(base.replace("attempt=1 verify=2/2 at", "attempt=2 verify=2/2 -->\n<!-- deploy: env=prod verify=0/2 at"))
        self.assertIn("verify=0/2", out)  # a later stamp with no attempt= is the latest


    def test_markers_are_read_the_way_a_reader_would(self):
        base = (FX / "single_stage_pass.md").read_text()
        overlay = ["--overlay", str(FX / "trunk.toml"), "--verify", "--cwd", str(HERE.parent)]

        def gate_on(text):
            with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
                f.write(text)
            return run("run", f.name, *overlay)

        passing = {
            "a ticked example inside a fence": base + '\n```\n- [x] item <!-- evidence: cmd="false" exit=0 -->\n```\n',
            "a marker start inside a quoted command": base.replace(
                '- [x] lint clean <!-- evidence: cmd="true" exit=0 -->',
                "- [x] lint clean <!-- evidence: cmd=\"grep -c '<!--' /dev/null || true\" exit=0 -->",
            ),
            "inline code that starts a line with three backticks": base.replace("## 1. Understand", "```x``` is inline\n## 1. Understand"),
            "evidence wrapped onto two lines after the item": base.replace(
                '  <!-- evidence: cmd="true" exit=0 -->', '  <!-- evidence: cmd="true"\n  exit=0 -->'
            ),
        }
        failed = [label for label, text in passing.items() if gate_on(text)[0] != 0]
        self.assertEqual(failed, [])
        # a longer fence that holds a shorter one does not hide what follows it
        code, out = gate_on(base + "\n````md\n```\n````\n<!-- phase: 7 reopened=2026-10-20T13:00Z -->\n")
        self.assertIn("pending [7]", out)
        # an exit code alone is not evidence
        code, out = gate_on(base.replace('<!-- evidence: note="single commit, revert is clean" -->', '<!-- evidence: cmd="" exit=0 -->'))
        self.assertIn("no evidence marker", out)


    def test_a_not_applicable_item_needs_a_reason_and_is_refused_where_t2_requires_the_work(self):
        base = (FX / "single_stage_pass.md").read_text()
        overlay = ["--overlay", str(FX / "trunk.toml")]

        def gate_on(text):
            with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
                f.write(text)
            return run("run", f.name, *overlay)

        build = "## 4. Build\n"
        code, out = gate_on(base.replace(build, build + '- [n/a] accessibility <!-- na: reason="no UI file changed" -->\n'))
        self.assertEqual(code, 0, out)
        self.assertIn("1 marked not applicable", out)
        code, out = gate_on(base.replace(build, build + "- [n/a] accessibility\n  <!-- na: reason=\"no UI\" -->\n"))
        self.assertEqual(code, 0, out)
        for bare in ("- [n/a] accessibility\n", '- [n/a] accessibility <!-- na: reason="" -->\n'):
            code, out = gate_on(base.replace(build, build + bare))
            self.assertEqual(code, 1, out)
            self.assertIn("no reason", out)
        t2 = base.replace("tier=T1", "tier=T2").replace(
            build,
            "## Threat\n<!-- section: name=threat required=T2 -->\n- [x] reviewed <!-- evidence: file=tests/fixtures/trunk.toml:1 -->\n"
            '- [n/a] spoofing <!-- na: reason="skipped" -->\n' + build,
        )
        code, out = gate_on(t2)
        self.assertEqual(code, 1, out)
        self.assertIn("T2-required section", out)

    def test_phase_5_at_t1_needs_a_marker_from_each_fresh_context_review(self):
        old = (FX / "single_stage_pass.md").read_text()
        new = old.replace("2026-10-20", "2026-12-03")  # the rule starts with runs begun on 2026-12-03
        bot = "<!-- review: source=bot findings=2 fixed=1 dismissed=1 -->\n"
        marker = "<!-- review: source={} findings=0 fixed=0 dismissed=0 -->\n"
        three = "".join(marker.format(s) for s in gate.REQUIRED_REVIEWS)

        def gate_on(text):
            with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
                f.write(text)
            return run("run", f.name, "--overlay", str(FX / "trunk.toml"))

        code, out = gate_on(new)
        self.assertEqual(code, 1, out)
        self.assertIn("no review: marker for code-review, security-review, test-gaps", out)
        code, out = gate_on(new.replace(bot, bot + three.replace(marker.format("test-gaps"), "")))
        self.assertEqual(code, 1, out)
        self.assertIn("no review: marker for test-gaps", out)
        code, out = gate_on(new.replace(bot, bot + three))
        self.assertEqual(code, 0, out)
        for exempt in (new.replace("tier=T1", "tier=T0"), old):  # a T0 run; a run started before the rule
            code, out = gate_on(exempt)
            self.assertEqual(code, 0, out)
        code, out = gate_on(new[: new.index("<!-- phase: 5 done=")])
        self.assertIn("fresh-context reviews", out)
        self.assertNotIn("FAIL", out)  # before Phase 5 is stamped the reviews are pending, not failed

    def test_overlay_warns_when_a_manual_project_waits_for_a_merge_that_never_comes(self):
        head = 'project = "p"\nship_model = "manual"\nbase_branch = "main"\nforbidden = []\ntext_rules = []\n'
        env = '[[environments]]\nname = "prod"\ndeployed_by = "{}"\nverify = ["true"]\n'
        for deployed_by, warned in (("auto-on-merge-to:main", True), ("human:Sam", False)):
            with tempfile.NamedTemporaryFile("w", suffix=".toml", delete=False) as f:
                f.write(head + env.format(deployed_by))
            code, out = run("overlay", f.name)
            self.assertEqual(code, 0, out)
            self.assertEqual("ship_model=manual but environment 'prod'" in out, warned, out)


if __name__ == "__main__":
    unittest.main()
