#!/usr/bin/env python3
"""Create a run record for one issue from assets/run-record.md, the project overlay, and the git baseline.

  new_run.py --id T87 --mode ship --tier T1 [--overlay PATH] [--project-dir DIR] [--tracker-ref TEXT]

Refuses to overwrite an existing record. Prints the path it wrote.
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import tomllib
from datetime import datetime, timezone
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
TEMPLATE = SKILL_DIR / "assets" / "run-record.md"


def git(repo: Path, *args: str) -> str:
    try:
        return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, timeout=30).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return ""


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--id", required=True, help="tracker id, e.g. T87, IT-12, 42")
    p.add_argument("--mode", required=True, choices=("learn", "ship"))
    p.add_argument("--tier", required=True, choices=("T0", "T1", "T2"))
    p.add_argument("--overlay", help="overlay TOML (default: <project-dir>/.claude/issue-workflow.toml)")
    p.add_argument("--project-dir", default=os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
    p.add_argument("--tracker-ref", default="", help="card/issue URL or path to paste into the record")
    args = p.parse_args(argv)

    def stop(message: str) -> int:
        print(f"new_run: {message}", file=sys.stderr)
        return 2

    # These values are written into the record, where the gate reads markers: keep them plain.
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", args.id):
        return stop("--id may hold letters, digits, dot, dash and underscore only")
    project_dir = Path(args.project_dir).resolve()
    overlay_path = Path(args.overlay) if args.overlay else project_dir / ".claude" / "issue-workflow.toml"
    overlay: dict = {}
    if overlay_path.is_file():
        try:
            overlay = tomllib.loads(overlay_path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
            return stop(f"cannot read the overlay {overlay_path}: {exc}")
    elif args.overlay:
        return stop(f"no overlay at {overlay_path}")
    else:
        print(f"note: no overlay at {overlay_path}; using generic defaults", file=sys.stderr)

    record_table = overlay.get("run_record", {})
    repo_name = overlay.get("repo_dir", ".")
    run_name = (record_table.get("dir") if isinstance(record_table, dict) else None) or "docs/issue-runs"
    if not isinstance(record_table, dict) or not isinstance(repo_name, str) or not isinstance(run_name, str):
        return stop("the overlay's repo_dir and run_record.dir must be text, and run_record a table")
    repo_dir = (project_dir / repo_name).resolve()
    run_dir = (project_dir / run_name).resolve()
    # The record is written under run_record.dir, so that must stay inside the project. repo_dir is
    # only read (the git baseline), and a project may keep its repository beside its docs folder.
    if not run_dir.is_relative_to(project_dir):
        return stop(f"the overlay's run_record.dir points outside the project: {run_dir}")
    project = overlay.get("project", project_dir.name)
    for label, value in (("--tracker-ref", args.tracker_ref), ("the overlay's project", project)):
        if not isinstance(value, str) or "<!--" in value or "-->" in value or "\n" in value:
            return stop(f"{label} may not contain a comment marker or a line break")
    target = run_dir / f"{args.id}.md"
    if target.exists() or target.is_symlink():
        print(f"refusing to overwrite existing record: {target}", file=sys.stderr)
        return 1

    branch = git(repo_dir, "rev-parse", "--abbrev-ref", "HEAD") or "?"
    head = git(repo_dir, "rev-parse", "--short=9", "HEAD") or "?"
    in_repo = git(repo_dir, "rev-parse", "--is-inside-work-tree") == "true"
    dirty = len([l for l in git(repo_dir, "status", "--porcelain").splitlines() if l.strip()]) if in_repo else "?"
    upstream = git(repo_dir, "rev-parse", "--abbrev-ref", "@{u}") or "none"

    text = TEMPLATE.read_text(encoding="utf-8").format(
        id=args.id,
        project=project,
        mode=args.mode,
        tier=args.tier,
        started=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
        overlay=str(overlay_path) if overlay_path.exists() else "none",
        repo_dir=str(repo_dir),
        branch=branch,
        head=head,
        dirty=dirty,
        upstream=upstream,
        tracker_ref=args.tracker_ref or "(fill in)",
    )
    run_dir.mkdir(parents=True, exist_ok=True)
    try:
        with target.open("x", encoding="utf-8") as handle:  # never through a link, never over a file
            handle.write(text)
    except FileExistsError:
        print(f"refusing to overwrite existing record: {target}", file=sys.stderr)
        return 1
    print(target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
