# Phase 0 - Ground

Goal: know the project, the issue, the risk, and the rules before anything else is read closely. Everything here is
cheap; skipping it is how a session builds the wrong thing or breaks a rule it never saw.

## 1. Load the overlay and the project's memory

1. Overlay: `<project dir>/.claude/issue-workflow.toml` (the absolute path of the project). Run
   `python3 ~/.claude/skills/issue-workflow/scripts/gate.py overlay <path>` and read the warnings. If the
   overlay is absent, say so. Without one the run is treated as a pull request to the default branch, with
   `docs/issue-runs` for the record and no CI chain, environments or tracker. If the project ships another way
   (a direct push, or by hand), the gate needs an overlay to know: offer to write a three-line one (`project`,
   `ship_model`, `base_branch`) from `assets/overlay.example.toml`, and wait for the user's answer. A new overlay
   file, like the run record, does not count as a dirty tree; it goes into the first commit of Phase 3. If the
   user says to go on without one (or the project's `CLAUDE.md` says it has none on purpose), go on: the gate
   will end at INCOMPLETE on its pull-request row, and the final readout says why. Such a run still follows
   the project's real way of shipping: ask which it is, and in Phase 5 use section 6 (no pull request) when
   the answer is a direct push or by hand.
2. This skill lives only at `~/.claude/skills/issue-workflow/`. If the project holds its own copy under
   `.claude/skills/issue-workflow/`, report it: a project skill that shares a root skill's name never runs,
   so the copy is dead weight and may be stale. Do not fix it mid-run.
3. Read, in this order, whichever exist: the project `CLAUDE.md` (root and nested), the overlay's `state_doc`, the
   tracker entry for this issue, the decision log(s), the lane's handoff file, and any architecture or requirements
   doc the state doc points to. Use absolute paths; the shell cwd drifts.
4. Core understanding files that are missing (`CLAUDE.md`, the state doc, the tracker file, the decision log): do
   not create them yet, because this phase must leave the working tree as it found it. List them in the run
   record; Phase 3 creates the stubs as the first commit on the branch and Phase 7 populates them. Never silently
   skip this.

## 2. Echo the rules you are bound by

Print the overlay's `forbidden` list and `text_rules` verbatim in your first message of the run. A rule that was
read but not said out loud is the one that gets broken three hours later.

## 3. Definition of ready

The issue is ready when its acceptance criteria exist, are testable (each one maps to a check you can run or a
thing a human can see), name who benefits, and bound the scope (what is explicitly out). If any of these is missing,
draft them from the tracker text and get them approved inside the Phase 1 batched question (ship mode) or at the
Phase 1 exit (learn mode). Record the AC list in the run record; Phase 4 maps tests onto it.

## 4. Classify the risk tier

Read `references/risk-tiers.md` and pick T0, T1, or T2 from what the change touches, not from how big it looks.
Write the tier and one line of reasoning in the run record. The tier can rise during the run; it can only fall with
a logged decision and the user's agreement.

## 5. Capture the baseline and open the run record

```
python3 ~/.claude/skills/issue-workflow/scripts/new_run.py --id <tracker id> --mode <learn|ship> --tier <T0|T1|T2> \
  --project-dir <project dir> --tracker-ref "<card or issue url/path>"
```

This writes `<run_record.dir>/<id>.md` with branch, HEAD, dirty-file count and upstream. Add the current test
counts and the latest CI conclusion on the base branch (`gh run list --branch <base> --limit 1`) by hand. In a
repository you did not write and have not built before, read `references/security.md` and run its config-file
scan before the first test run or build: running the tests executes the repository's config. If the
working tree is dirty, stop and ask: uncommitted work from another card must not ride along. The run record this
step wrote, and an overlay written in step 1, are new files that do not count.

## 6. Move the tracker to "start"

Use the overlay's `tracker.transitions.start`. When `tracker.skill` is set, invoke that skill and let it handle the
fresh read, the dry run, and the approved write. Otherwise: a write to any hosted tracker (Trello, GitHub Issues,
Linear, Jira) is shown as a dry run first and approved by the user per call; a markdown tracker file in the
project is edited in Phase 3, on the branch, so this phase leaves the tree clean. Write the resulting state, or
the move still to make, in the run record.

## 7. Grounding summary and gate

End the phase with 3-5 lines: what this project is, where this issue sits, which files it will likely touch, the
tier, and the mode. Then stamp `<!-- phase: 0 done=<ts> -->` in the run record.

Gate: overlay validated (or declared absent) · rules echoed · DoR met or AC drafted for approval · tier written ·
run record exists with a baseline · tracker transition attempted and recorded.

Sources: Scrum Guide 2020, Definition of Done (https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf);
NIST SP 800-218 SSDF PW.1 (https://csrc.nist.gov/pubs/sp/800/218/final).
