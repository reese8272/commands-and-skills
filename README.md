# commands-and-skills

My Claude Code skills and slash commands, kept in one place so I can track them and use them on
other machines. This repository holds copies. The working originals live in `~/.claude/` on my
laptop.

## Layout

```
skills/<name>/SKILL.md    one folder per skill, with its references, assets and scripts
commands/<name>.md        one file per slash command
```

## Use one somewhere else

Copy what you want into your Claude Code folder. A skill is a whole folder; a command is one file.

```bash
git clone https://github.com/reese8272/commands-and-skills.git
cd commands-and-skills
mkdir -p ~/.claude/skills ~/.claude/commands

cp -r skills/defend ~/.claude/skills/        # a skill
cp commands/grill-me.md ~/.claude/commands/  # a command
```

Start a new Claude Code session, then type `/defend` or `/grill-me`.

Where cloning is not possible, open the file on GitHub, press **Raw**, and save it at the same path
under `~/.claude/`.

## Learn while I code

These work anywhere with nothing else installed.

| Name | Kind | What it does |
|---|---|---|
| `defend` | skill | Makes me explain, justify and stress-test a change before it ships. Each gap it logs climbs three levels: explain it, write its lines, rebuild it with no AI (`defend review`, `defend lines`, `defend build`). |
| `learn-portable` | skill | Teaches any subject from a `LEARNING.md`, and builds that file from researched sources when there is none. Modes: `status`, `close`, `drill`, `sharpen`, `new <topic>`. Keeps the learning file out of a shared repository's history. |
| `grill-me` | command | Interviews me about a plan before any code is written. |
| `explain-before-implement` | command | I explain the approach first; no code until I have. |
| `struggle-first` | command | I attempt the problem before the assistant helps. |
| `rubber-duck` | command | Questions only. No answers, no hints. |
| `find-the-bug` | command | Coaches me to find the bug myself. |
| `concept-check` | command | Quizzes me on one concept from the code just written. |
| `post-mortem` | command | Short retrospective on the decisions that taught the most. |
| `tdd` | command | Strict red, green, refactor, one behaviour at a time. |

## Review and quality

`code-review`, `test-gaps`, `doc-check`, `architecture-review`, `production-code`,
`production-principles`, `production-process`, `production-security`, `production-tech`,
`production-standard`, `assess` with the `production-assessment` skill, `best-practices`,
`walk-me-through`, `update-notes`, `brief`, `high-level`, `write-a-prd`, `prd-to-issues`.

These do their main job anywhere. Several say "load the project profile" and point at
`~/.claude/rules/registry.md`, a file on my laptop. Without it that step has nothing to read and
the generic defaults apply. `high-level` reads `~/.claude/commands/brief.md`, so copy `brief` with
it.

## Needs more of my laptop setup

These call scripts or files under `~/.claude/` that are not in this repository (a project
registry, an issues log, a rules folder). They are here to keep track of them. Elsewhere they run
only in part.

- `issue-workflow` (skill): the phases, the run record and `scripts/gate.py` work anywhere, as
  long as the skill is installed at `~/.claude/skills/issue-workflow/`. Not available elsewhere:
  the issues-log lookup, the optional second-opinion step, the `/close-out` at the end, and the
  `adaptive-code-teacher` agent that learn mode can call. Those steps are skipped.
- `website` (command) with `website-building` (skill): the standards and checklists are
  self-contained; the command's project set-up steps expect the registry.
- `root-cause`, `log-issue` (skills): expect an issues log at `~/.claude/ISSUES_LOG.md`.
- `hq`, `left-off`, `second-opinion` (skills) and `close-out` (command): built on the registry
  script and do little without it.

## Not here

- My own `learn` skill, which is tied to the laptop's registry and a private learner profile.
  `learn-portable` is the version of it that stands alone.
- The commands that run my personal daily log.
- Skills written for one client's project.
- The skills that ship with Claude.
