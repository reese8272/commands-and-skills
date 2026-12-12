---
name: left-off
description: >-
  Read a project's handoff by short name from the registry, from any directory. Use for /left-off,
  "where did I leave off on X", "catch me up on X", "what's the state of X", "list my projects".
  A group name such as `client-a` reads each of its lanes separately; `all` gives one line per project.
argument-hint: "[name | group | all]"
allowed-tools: Read Bash(python3 -B /home/reese/.claude/scripts/registry.py *)
---

# /left-off: read any project's handoff by name

Read-only. This skill never edits a handoff; `/close-out` is the only writer.

Argument: `$ARGUMENTS`

The registry is `~/.claude/registry/projects.toml`. Always go through the script; never search the
disk for handoff files.

## Pick the case from the argument

| Argument | Do this |
|---|---|
| empty | Run `python3 -B /home/reese/.claude/scripts/registry.py resolve --cwd "$PWD"`. One entry: treat it as that name. `match: ambiguous`: list the members and ask which lane. Exit 3 (no project here): behave as `all`. |
| `all` | Run `python3 -B /home/reese/.claude/scripts/registry.py board` and print its output verbatim in a code block (the same board `/hq` shows). Do not open any handoff. Point out the flagged rows in one line. |
| one name or alias | Run `python3 -B /home/reese/.claude/scripts/registry.py resolve <name>`, then read **that entry's handoff files only** (see "Reading one handoff"). |
| a group (the output starts with `group:`) | One subagent per member, launched together (see "Reading a group"). |
| unknown (exit 4, output starts `No project named`) | Print the script's message (close matches and the name list) and stop. Read nothing. |

## Reading one handoff

1. If the entry has `front_door:`, read that file first; it is the project's real starting point.
2. Read each file on the entry's `handoff:` lines, entry point first. Read from the top through the
   first CURRENT FOCUS block and the WHAT WORKS NOW section after it, 400 lines at most per file. If the
   file is longer, say how much was not read. If a handoff file does not exist, say "no handoff
   written yet" and name the tracker instead; do not go looking for another file.
3. Name the tracker and the decision log; do not open them unless asked.
4. If the entry has `tracker_live:`, repeat that line as a warning: live state must be re-read
   before any statement about it.
5. If `privacy:` is `restricted`, add: "copy a document to the scratchpad before editing it".

Take the date and the age from that project's line in
`python3 -B /home/reese/.claude/scripts/registry.py summary` (it counts days in UTC, as the handoff is
stamped); do not work the age out yourself. If that line shows no date (`undated`, `MISSING` or
`NONE`), print what it shows in place of the date and the age.

Answer in this fixed shape:

```
<name> | <file> | last updated <date> (<N> days ago)
FOCUS: one sentence
NEXT: up to three numbered actions
BLOCKED ON: who or what, or "nothing"
DO NOT REDO: up to two items from "what works now"
WARNINGS: stale stamps, live trackers, dates that have passed
READ MORE: tracker path, decisions path
```

Report what the file says. If its date or a deadline in it has passed, say so; do not guess what
happened since.

## Reading a group

Lanes are kept apart on purpose: one lane's state must never be merged into another's.

- Launch one subagent per member in a single message (four at most at a time), passing
  `model: sonnet` (the `left-off.lane` row of `~/.claude/registry/models.toml`). Get each member's
  entry with `resolve <member>`. Give each subagent only its own entry, the steps under "Reading one
  handoff", the fixed shape, and these three lines: "Read-only: change no file. Read only the files
  on your entry's `front_door:` and `handoff:` lines. Never print a secret value; refer to keys and
  hosts by name only."
- Print the returned blocks under one heading per lane, in the script's member order.
- Do not write a combined next-steps list. If the same item appears in two lanes, leave it in both
  and name the lane that owns it.

## Rules

- No project path is written in this file. If a name is missing, tell the user to add an entry to
  the registry and run `python3 -B /home/reese/.claude/scripts/registry.py check`.
- Never print a secret value; refer to keys and hosts by name only.
