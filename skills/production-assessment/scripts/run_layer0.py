#!/usr/bin/env python3
"""Layer 0 of the production assessment: the deterministic floor.

PROJECT-AGNOSTIC TEMPLATE — see ../SKILL.md header for how to customize.
Quick customization map:
  - _CANDIDATE_SOURCES: hardcode your project's top-level source dirs/files,
    OR drop a `sources.json` next to this script (list of strings) which
    overrides the auto-discovery.
  - PIP_AUDIT_IGNORES: add accepted-risk CVE IDs, each with a justification
    comment pointing to the project's decision log entry.
  - GATES: drop any that don't apply to the project's stack (e.g. no mypy in a
    pure-JS project); add equivalents for your language (eslint, tsc, jest,
    npm audit, golangci-lint, go test, cargo audit, etc.).

Runs the configured linters / type checkers / coverage / security scanners /
dep-audit, compares against baselines in `docs/assessment/baselines.json`,
writes `docs/assessment/_machine.json`, and exits non-zero if any gate
regressed.

This is the part of the assessment that must have perfect recall and cost zero
model context. Claude reads _machine.json, never the raw tool output.

Usage:
    python3 run_layer0.py                      # run all gates, fail on regression
    python3 run_layer0.py --update-baseline    # capture current results as the new floor
    python3 run_layer0.py --require-coverage   # treat a skipped coverage run as failure (CI)
    python3 run_layer0.py --strict             # treat any skipped gate as failure
    python3 run_layer0.py --gates freshness --require-fresh  # scheduled staleness check
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def _find_repo_root() -> Path:
    """Walk up from cwd looking for a .git dir; fall back to cwd."""
    here = Path.cwd().resolve()
    for candidate in [here, *here.parents]:
        if (candidate / ".git").exists():
            return candidate
    return here


REPO_ROOT = _find_repo_root()
ASSESS_DIR = REPO_ROOT / "docs" / "assessment"
BASELINES_PATH = ASSESS_DIR / "baselines.json"
MACHINE_PATH = ASSESS_DIR / "_machine.json"
SKILLS_DIR = REPO_ROOT / ".claude" / "skills"
SOURCES_OVERRIDE = Path(__file__).resolve().parent / "sources.json"
STALENESS_DAYS = 90  # a skill unverified longer than this is flagged

# Auto-discovery default. Edit this list (or drop a sources.json next to this
# script) to lock in the project's actual top-level packages and entry files.
# The default tries to be smart: it picks up any top-level directory that looks
# like source code and any top-level .py file, excluding common non-source dirs.
_EXCLUDE_DIRS = {
    ".git", ".venv", "venv", "env", "node_modules", "dist", "build",
    "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache",
    "docs", "tests", "test", ".claude", ".github", "static",
    "migrations", "alembic", "scripts",
}


def _autodiscover_sources() -> list[str]:
    out: list[str] = []
    for p in sorted(REPO_ROOT.iterdir()):
        name = p.name
        if name.startswith(".") and name != ".":
            continue
        if p.is_dir() and name not in _EXCLUDE_DIRS:
            # Heuristic: include only dirs that contain at least one .py file.
            if any(p.rglob("*.py")):
                out.append(name)
        elif p.is_file() and name.endswith(".py") and name != "setup.py":
            out.append(name)
    return out


def _load_sources_override() -> list[str] | None:
    if not SOURCES_OVERRIDE.exists():
        return None
    try:
        data = json.loads(SOURCES_OVERRIDE.read_text())
        if isinstance(data, list) and all(isinstance(x, str) for x in data):
            return [s for s in data if (REPO_ROOT / s).exists()]
    except json.JSONDecodeError:
        pass
    return None


_CANDIDATE_SOURCES: list[str] | None = None  # filled by _sources() on first call


def _sources() -> list[str]:
    global _CANDIDATE_SOURCES
    if _CANDIDATE_SOURCES is None:
        override = _load_sources_override()
        _CANDIDATE_SOURCES = override if override is not None else _autodiscover_sources()
    return list(_CANDIDATE_SOURCES)


DEFAULT_BASELINES = {
    "ruff_issues": 0,
    # The gradual gates start permissive so they never red-wall an existing
    # codebase. Run --update-baseline once to capture reality, then tighten
    # mypy_errors toward 0 and the security gates to 0 as the backlog clears.
    "mypy_errors": 1_000_000,
    "coverage_line_rate": 0.0,  # a floor: coverage must not drop below this
    "bandit_high": 1_000_000,
    "bandit_medium": 1_000_000,
    "pip_audit_vulns": 1_000_000,
}


def _have(tool: str) -> bool:
    return shutil.which(tool) is not None


def _run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=REPO_ROOT, capture_output=True, text=True, check=False)


def _load_baselines() -> tuple[dict, dict]:
    """(the ceilings in force, what the baselines file itself holds).

    A metric the file does not name falls back to the permissive default, so the second value
    lets the caller say which gates are really being held to a recorded number.
    """
    recorded: dict = {}
    if BASELINES_PATH.exists():
        data = json.loads(BASELINES_PATH.read_text())
        recorded = data if isinstance(data, dict) else {}
    return {**DEFAULT_BASELINES, **recorded}, recorded


def _broken(tool: str, proc: subprocess.CompletedProcess[str]) -> dict:
    """A tool that crashed has not measured anything: that is a failure, never a clean result."""
    lines = [ln.strip() for ln in (proc.stderr or proc.stdout or "").splitlines() if ln.strip()]
    said = lines[-1][:200] if lines else "no output"
    return {"status": "fail", "detail": f"{tool} did not run cleanly (exit {proc.returncode}): {said}"}


# --- individual gates -------------------------------------------------------
# Each returns a dict: {"status": ok|fail|skipped, "value": ..., "detail": ...}


def gate_ruff() -> dict:
    if not _have("ruff"):
        return {"status": "skipped", "detail": "ruff not installed"}
    proc = _run(["ruff", "check", ".", "--output-format", "json"])
    if proc.returncode not in (0, 1):  # 0 clean, 1 issues found; anything else is ruff failing
        return _broken("ruff", proc)
    try:
        issues = len(json.loads(proc.stdout or "[]"))
    except json.JSONDecodeError:
        return _broken("ruff", proc)
    return {"status": "ok", "value": issues, "metric": "ruff_issues", "compare": "max"}


def gate_mypy() -> dict:
    if not _have("mypy"):
        return {"status": "skipped", "detail": "mypy not installed"}
    sources = _sources()
    if not sources:
        return {"status": "skipped", "detail": "no source dirs discovered"}
    proc = _run(["mypy", *sources, "--no-error-summary", "--no-color-output"])
    if proc.returncode not in (0, 1):  # 2 is a blocking error: mypy stopped early, so its count is short
        return _broken("mypy", proc)
    errors = sum(1 for ln in proc.stdout.splitlines() if ": error:" in ln)
    return {"status": "ok", "value": errors, "metric": "mypy_errors", "compare": "max"}


def gate_coverage() -> dict:
    if not _have("pytest"):
        return {"status": "skipped", "detail": "pytest not installed"}
    sources = _sources()
    if not sources:
        return {"status": "skipped", "detail": "no source dirs discovered"}
    cov_targets: list[str] = []
    for s in sources:
        cov_targets += ["--cov", s.removesuffix(".py")]
    xml_out = ASSESS_DIR / "_coverage.xml"
    xml_out.unlink(missing_ok=True)  # a report left by an earlier run must never be read as this run's
    try:
        proc = _run(
            [
                "pytest",
                "-q",
                "--no-header",
                *cov_targets,
                "--cov-report",
                f"xml:{xml_out}",
            ]
        )
        if proc.returncode != 0:
            # Coverage of a red suite means nothing: failing or uncollected tests fail the gate.
            tail = " | ".join(proc.stdout.splitlines()[-3:])[:200]
            if proc.returncode == 5:  # pytest's code for "no tests were collected"
                return {"status": "skipped", "detail": "no tests collected"}
            if not xml_out.exists() and proc.returncode in (2, 4):
                return {"status": "skipped", "detail": f"pytest could not run with coverage (exit {proc.returncode}): {tail}"}
            return {"status": "fail", "detail": f"the tests did not pass (pytest exit {proc.returncode}): {tail}"}
        if not xml_out.exists():
            tail = "\n".join(proc.stdout.splitlines()[-5:])
            return {"status": "skipped", "detail": f"no coverage.xml; tail: {tail}"}
        try:
            rate = float(ET.parse(xml_out).getroot().get("line-rate", "0")) * 100
        except (ET.ParseError, ValueError) as exc:
            return {"status": "fail", "detail": f"coverage report unreadable: {exc}"}
    finally:
        xml_out.unlink(missing_ok=True)
    return {
        "status": "ok",
        "value": round(rate, 2),
        "metric": "coverage_line_rate",
        "compare": "min",
    }


def gate_bandit() -> dict:
    if not _have("bandit"):
        return {"status": "skipped", "detail": "bandit not installed"}
    dirs = [s for s in _sources() if not s.endswith(".py")]
    if not dirs:
        return {"status": "skipped", "detail": "no source dirs to scan"}
    proc = _run(["bandit", "-r", *dirs, "-f", "json", "-q"])
    if proc.returncode not in (0, 1) or not proc.stdout.strip():
        return _broken("bandit", proc)
    try:
        results = json.loads(proc.stdout).get("results", [])
    except (json.JSONDecodeError, AttributeError):
        return _broken("bandit", proc)
    high = sum(1 for r in results if r.get("issue_severity") == "HIGH")
    med = sum(1 for r in results if r.get("issue_severity") == "MEDIUM")
    return {
        "status": "ok",
        "value": {"high": high, "medium": med},
        "metric": "bandit",
        "compare": "split",
    }


# Accepted-risk CVEs: advisories with no clean fix in our compatible range.
# Each entry MUST be justified in the project's decision log (e.g. docs/DECISIONS.md)
# and pinned in lockstep with any pyproject.toml [tool.pip-audit].ignore-vulns.
# Revisit on every dependency bump — an ID drops off this list the moment a
# compatible fix ships.
#
# Format:
#   PIP_AUDIT_IGNORES = {
#       "GHSA-XXXX-XXXX-XXXX",  # short reason + decision-log pointer
#   }
PIP_AUDIT_IGNORES: set[str] = set()


def gate_pip_audit() -> dict:
    if not _have("pip-audit"):
        return {"status": "skipped", "detail": "pip-audit not installed"}
    cmd = ["pip-audit", "-f", "json"]
    for vuln_id in sorted(PIP_AUDIT_IGNORES):
        cmd += ["--ignore-vuln", vuln_id]
    proc = _run(cmd)
    if proc.returncode not in (0, 1) or not proc.stdout.strip():
        return _broken("pip-audit", proc)  # no network, a resolver error: nothing was audited
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return _broken("pip-audit", proc)
    deps = data if isinstance(data, list) else data.get("dependencies", []) if isinstance(data, dict) else []
    vulns = sum(len(d.get("vulns", [])) for d in deps if isinstance(d, dict))
    return {"status": "ok", "value": vulns, "metric": "pip_audit_vulns", "compare": "max"}


def gate_freshness() -> dict:
    """Flag skills whose `last_verified` frontmatter is older than STALENESS_DAYS.

    Warn-only by default (status 'stale' does not fail the run); the scheduled
    re-verification job runs with --require-fresh to make staleness a hard fail.
    """
    if not SKILLS_DIR.exists():
        return {"status": "skipped", "detail": "no .claude/skills/ in this repo"}
    skills = sorted(SKILLS_DIR.glob("*/SKILL.md"))
    if not skills:
        return {"status": "skipped", "detail": "no skills found"}
    today = dt.datetime.now(dt.timezone.utc).date()  # stamps are written in UTC
    ages: dict[str, int | None] = {}
    stale: list[str] = []
    for sk in skills:
        name = sk.parent.name
        m = re.search(r"^last_verified:\s*(\d{4}-\d{2}-\d{2})", sk.read_text(), re.MULTILINE)
        if not m:
            ages[name] = None
            stale.append(f"{name} (no last_verified)")
            continue
        try:
            age = (today - dt.date.fromisoformat(m.group(1))).days
        except ValueError:
            ages[name] = None
            stale.append(f"{name} (last_verified is not a date)")
            continue
        ages[name] = age
        if age > STALENESS_DAYS:
            stale.append(f"{name} ({age}d)")
        elif age < 0:
            stale.append(f"{name} (last_verified is in the future)")
    return {
        "status": "stale" if stale else "ok",
        "value": {"ages_days": ages, "stale": stale, "threshold_days": STALENESS_DAYS},
        "metric": "freshness",
        "compare": "self",
    }


GATES = {
    "ruff": gate_ruff,
    "mypy": gate_mypy,
    "coverage": gate_coverage,
    "bandit": gate_bandit,
    "pip_audit": gate_pip_audit,
    "freshness": gate_freshness,
}


def _evaluate(results: dict, baselines: dict) -> tuple[dict, dict]:
    """Return (status_by_gate, measured_baseline_values)."""
    status: dict[str, str] = {}
    measured: dict[str, float | int] = {}
    for name, res in results.items():
        if res["status"] != "ok":
            status[name] = res["status"]
            continue
        if res.get("compare") == "self":  # gate set its own status (e.g. freshness)
            status[name] = "ok"
            continue
        if res["compare"] == "split":  # bandit: high & medium
            high, med = res["value"]["high"], res["value"]["medium"]
            measured["bandit_high"] = high
            measured["bandit_medium"] = med
            ok = high <= baselines["bandit_high"] and med <= baselines["bandit_medium"]
        elif res["compare"] == "min":  # coverage floor
            measured[res["metric"]] = res["value"]
            ok = res["value"] >= baselines[res["metric"]] - 0.01
        else:  # max ceiling (ruff, mypy, pip-audit)
            measured[res["metric"]] = res["value"]
            ok = res["value"] <= baselines[res["metric"]]
        status[name] = "ok" if ok else "fail"
    return status, measured


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--update-baseline", action="store_true")
    ap.add_argument("--require-coverage", action="store_true")
    ap.add_argument(
        "--require-fresh",
        action="store_true",
        help="fail if any skill's last_verified is stale (scheduled job)",
    )
    ap.add_argument(
        "--strict",
        action="store_true",
        help="fail when any selected gate was skipped (a missing tool is not a pass)",
    )
    ap.add_argument(
        "--gates",
        default="all",
        help=(
            "comma-separated subset to run (e.g. 'mypy,bandit'); default 'all'. "
            f"choices: {','.join(GATES)}"
        ),
    )
    args = ap.parse_args()

    if args.gates == "all":
        selected = dict(GATES)
    else:
        wanted = [g.strip() for g in args.gates.split(",") if g.strip()]
        unknown = [g for g in wanted if g not in GATES]
        if unknown:
            ap.error(f"unknown gate(s): {', '.join(unknown)}")
        if not wanted:
            ap.error("--gates names no gate")
        selected = {name: GATES[name] for name in wanted}

    ASSESS_DIR.mkdir(parents=True, exist_ok=True)
    baselines, recorded = _load_baselines()
    results = {name: fn() for name, fn in selected.items()}
    status, measured = _evaluate(results, baselines)

    if args.update_baseline:
        # Only what was measured is written: a gate that did not run keeps its recorded number and
        # never has the permissive default saved as if it were a baseline.
        new_baselines = {**recorded, **measured}
        BASELINES_PATH.write_text(json.dumps(new_baselines, indent=2) + "\n")
        print(f"Baselines updated → {BASELINES_PATH.relative_to(REPO_ROOT)}")
        for metric, value in measured.items():
            before = recorded.get(metric)
            worse = before is not None and (value < before if metric == "coverage_line_rate" else value > before)
            print(f"  {metric}: {before if before is not None else '(none)'} -> {value}" + ("   LOOSENED" if worse else ""))
        return 0

    failed = []
    skipped = []
    for name in selected:
        if status[name] == "fail":
            failed.append(name)
        elif status[name] == "skipped":
            skipped.append(name)
    notes = []
    if args.require_coverage and "coverage" in skipped:
        notes.append(f"FAIL: coverage required but was skipped ({results['coverage'].get('detail')})")
        failed.append("coverage")
        status["coverage"] = "fail"
    if status.get("freshness") == "stale":
        stale = results["freshness"]["value"]["stale"]
        if args.require_fresh:
            notes.append(f"FAIL: skills stale (--require-fresh): {stale}")
            failed.append("freshness")
            status["freshness"] = "fail"
        else:
            notes.append(f"WARN: skills due for re-verification (>{STALENESS_DAYS}d): {stale}")
    if args.strict and skipped:
        notes.append(f"FAIL: --strict and these gates did not run: {', '.join(skipped)}")
        failed += skipped
    skipped = [name for name in selected if status[name] == "skipped"]  # after the escalations
    unrecorded = sorted(set(measured) - set(recorded))
    if unrecorded:
        notes.append(
            f"WARN: no recorded baseline for {', '.join(unrecorded)}; the permissive default applies. "
            "Run --update-baseline once the numbers are right."
        )

    # Written after every escalation, so the file says what the exit code says.
    summary = {
        "generated": dt.datetime.now(dt.timezone.utc).isoformat(),
        "repo_root": str(REPO_ROOT),
        "sources": _sources(),
        "baselines": baselines,
        "baselines_recorded": sorted(recorded),
        "result": "fail" if failed else "pass",
        "failed": sorted(set(failed)),
        "skipped": skipped,
        "pip_audit_ignores": sorted(PIP_AUDIT_IGNORES),
        "gates": {name: {**results[name], "gate_status": status[name]} for name in selected},
    }
    MACHINE_PATH.write_text(json.dumps(summary, indent=2) + "\n")

    print("Layer 0 — deterministic gates")
    for name in selected:
        val = results[name].get("value", results[name].get("detail", ""))
        print(f"  {name:10s} {status[name]:8s} {val}")
    print(f"\nWrote {MACHINE_PATH.relative_to(REPO_ROOT)}")
    for note in notes:
        print(note)

    if failed:
        print(f"\nGATES FAILED: {', '.join(sorted(set(failed)))}")
        return 1
    if skipped:
        print(f"\nAll runnable gates passed. NOT CHECKED (skipped): {', '.join(skipped)}")
    else:
        print("\nAll gates passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
