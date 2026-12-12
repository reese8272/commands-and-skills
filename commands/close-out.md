---
description: Write or refresh the project's handoff file (LEFT_OFF.md, or the lane's handoff from the registry) so a new session can resume exactly where this one stopped. Works in git repos and plain folders.
argument-hint: "[emphasis or lane name]"
---

# /close-out

Write or refresh the project's handoff file so a brand-new Claude context, with zero memory of this
session, can read that one file and resume exactly where we left off.

The handoff is a **living handoff contract**, not a changelog and not a source of truth. It orients
the next session and points to the canonical docs; it never duplicates them.

Optional emphasis passed by the user: $ARGUMENTS

---

## Phase 0 — Find the handoff file (registry first)

If the first word of the arguments is a project or lane in the registry
(`python3 -B /home/reese/.claude/scripts/registry.py resolve <word>` exits 0 and prints one entry)
and this session worked on that project, that entry is the one to close out and the rest is
emphasis. If the word resolves to a project this session did not work on, decide which he meant: a
name standing alone (`/close-out cfo`) means that project, so say there is nothing here to write for
it and stop; a word that opens a sentence (`root cause found`, `log rotation still open`) is
emphasis. A group name prints several entries; apply the same test. When it does name the group:
if this session worked on none of its lanes, say there is nothing here to write and stop;
otherwise close out the lane or lanes it worked on, asking which only if that is not obvious. In
every other case the whole
argument is emphasis: run `python3 -B /home/reese/.claude/scripts/registry.py resolve --cwd "$PWD"`.

- **One entry:** its first `handoff:` line is the file to write. If the entry prints no `handoff:`
  line (the Claude root has none), say that no handoff is registered for it and write nothing. Note `path`, `repo_dir`, `git`
  (whether the code repository is a git repo), `handoff_git` (whether the handoff file itself is
  under version control), `archive`, `tracker` and `privacy`; the later phases use them.
- **`match: ambiguous`:** the folder holds several lanes. Identify which lane(s) this session worked
  on (ask if it is not obvious), resolve each by name, and refresh **only those** handoff files and
  their trackers. Never write one lane's state into another lane's file.
- **Exit 3 (not registered):** write `LEFT_OFF.md` at the git root, or in the working directory when
  there is no repository. At the end, print the TOML block that would register the project and
  offer to add it to `~/.claude/registry/projects.toml`.

Wherever this command says `LEFT_OFF.md`, read "the handoff file found here". The registry decides
which file is written; the project's `CLAUDE.md` may add what a lane's handoff should hold.

## Phase 1 — Gather real state (do not guess)

Read the existing handoff first; keep whatever is still true.

**When `git: yes`** (run each against the entry's `repo_dir` with `git -C`):

- `git rev-parse --abbrev-ref HEAD` and `git log -6 --oneline` — current branch and recent commits
- `git status --short` — uncommitted and untracked changes
- `git rev-list --left-right --count @{u}...HEAD` if there is an upstream; and if `origin/main`
  exists, `git rev-list --left-right --count origin/main...HEAD` — ahead or behind the trunk
- If it is a GitHub repo: `(cd "<repo_dir>" && gh run list --limit 5)` — current CI and deploy status.
  `gh` reads the repository from the folder it runs in, so run it there, not from this session's folder.

**When `git: no`:** run no git command. The header says "Not a git repo". If a handoff already
exists, list the files changed since it was written, newest first, ten at most (quote both paths;
several contain spaces):

```bash
find "<path>" -type f -newer "<handoff>" -not -path '*/node_modules/*' -not -path '*/.git/*' \
  -printf '%T@ %p\n' | sort -rn | head -10
```

Then extract from **this conversation** (only you have it): the single active goal, the in-flight
blocker if any, the exact next action, and anything already proven that should not be re-debugged.

## Phase 2 — Write the handoff

Before writing:

- **`privacy: restricted`:** copy the existing handoff to the session scratchpad first and say where
  the copy is and that it lasts only as long as this session. Do not create a folder inside a
  restricted project.
- **`handoff_git: no`, not restricted:** the handoff has no history of its own. Copy the existing
  file into `<path>/backups/` as `<handoff file name>.bak-<YYYY-MM-DD>` first (create the folder if
  it is missing; if today's copy exists, keep it) and say where the copy is.
- **The entry has `archive:` and the focus has changed:** move the previous CURRENT FOCUS block (the
  heading and everything under it up to the next section of the same level) to the top of that
  archive file, verbatim, under a line `<!-- cut: <handoff file> <today's date> -->`. Then write the
  new block. When the goal is the same and only the progress moved, edit the block in place. A
  handoff holds one current focus; older ones live in the archive.

Use real values from Phase 1. Never invent IDs, hosts, URLs, or SHAs. Keep it tight and high-signal:
a reader should orient in under a minute. Include these sections:

1. **Header** — a line containing `Last updated` and today's date (`date -u +%F`), then branch +
   HEAD short-sha and working-tree state (or "Not a git repo").
2. **CURRENT FOCUS** — a heading containing the words `CURRENT FOCUS`, the ONE isolated goal in a
   sentence, then **→ NEXT ACTION**: a numbered list of the precise steps to resume (exact commands,
   what to check). If blocked, name the blocker and its most likely cause.
3. **WHAT WORKS NOW** — what is done and verified, so the next session does not re-investigate it.
4. **THE ARC THAT LED HERE** — a short numbered history of how this goal came to be.
5. **KEY COORDINATES & FACTS** — a table of load-bearing specifics: URLs, IDs, hosts, branch,
   image and artifact names, where credentials live (by **name only**, never values).
6. **CONSTRAINTS & GOTCHAS** — non-obvious traps for the next session (for example "verify
   origin/main is current first", "secrets are write-only", "pushing to main triggers a deploy").
7. **POINTERS** — links to the project's canonical source-of-truth docs, its tracker and decision
   log from the registry, and any memory directory.

The `Last updated` line and the `CURRENT FOCUS` heading are what `/left-off all` reads; keep both.

## Phase 3 — Keep things honest

- If the project has a source-of-truth doc set (for example `docs/SOT.md`, `PROJECT_STATE.md`), make
  sure the handoff is consistent with it and registered in the file layout if the project tracks
  one. Do not duplicate their content; point to them.
- When the session changed an item's status, update the lane's `tracker:` file. A hosted board (the
  entry has `tracker_live:`) is never written from here: say which move is waiting and leave it to
  the owner or the project's tracker skill.
- Run `python3 -B /home/reese/.claude/scripts/registry.py memory` and report any error line for this
  project's memory folder (a broken index, something that looks like a credential). Fix an error you
  caused in this session; list the others. Do not tidy memory beyond that here.
- If you ran this as the close-out of an issue workflow (where you are already committing doc and
  state updates) and `handoff_git: yes`, include the handoff in that same commit. Otherwise write
  the file and let the user decide whether to commit; say it is ready. With `handoff_git: no` there
  is nothing to commit.

## Rules

- The handoff is LIVING: overwrite stale content, preserve what is still accurate.
- It is the entry point, NOT the source of truth; it must point to the real docs.
- **Never write a secret value.** Reference keys, tokens and hosts by name only.
- This command is personal and global: it must work in any folder. Assume nothing project-specific
  beyond what the registry and Phase 1 reveal.
- This command reads the conversation it runs in, so it cannot be handed to a subagent: `/hq` refuses
  to dispatch it. Run it in the session that did the work.
- Learning progress is not written here. `/learn close` owns the session table and notes; this
  command only names the learning path as the focus when it is the project's current work.
