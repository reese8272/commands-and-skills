---
name: learn-portable
description: >-
  Run or resume a learning session on anything in the current folder, driven by a LEARNING.md
  file. Use for /learn-portable, "teach me X", "next session", "pick up the learning path",
  "quiz me", "drill me", "grill me on X", "wrap up the session". When the folder has no learning
  file, researches the subject from several sources and builds one first. Self-contained: needs
  no registry, script or other skill.
argument-hint: "[new <topic> | status | close | drill | sharpen]"
---

# Learn (portable): one method, one learning file per subject

The method lives here. Each subject has one `LEARNING.md` that holds the units, the progress, the
resume point and the notes. Nothing else is needed: no registry, no ledger, no scripts.

Arguments: `$ARGUMENTS`

## 1. Find the learning file

First match wins:

1. A path the learner gave.
2. The nearest `LEARNING.md`, walking up from the working directory.
3. `~/learning/<name of the repository's top folder>/LEARNING.md`, which is where a learning file
   kept outside a shared repository goes (section 4).
4. None of these: there is no learning file yet. Go to **build** mode.

Read the learning file's frontmatter and Map before anything else. **The learning file wins over
this skill wherever they differ** (session rules, preflight, what banks a unit). It never
overrides the non-negotiables below.

## 2. Pick the mode

| Mode | When | Read |
|---|---|---|
| **resume** | no mode word, and a learning file exists | `references/method.md`, `references/session.md` |
| **build** | no learning file exists, or `new <topic>` in a folder without one | `references/build.md` |
| **new** | `new <topic>` and a learning file exists | add the topic as a unit per `references/build.md`, "Adding a unit", then run it as **resume** |
| **status** | `status` | print the units table, the resume line and the next unit. Then stop. No teaching. |
| **close** | `close`, "wrap up", "save the session" | `references/session.md`, section "Close" |
| **drill** | `drill`, "quiz me" | `references/drill.md` |
| **sharpen** | `sharpen`, "grill me on X" | `references/sharpen.md` |
| anything else | | ask once whether it is a new subject, then **new** or **build** |

The references are in the `references/` folder next to this file. Read only the ones the mode
names.

## 3. Non-negotiables (every mode)

1. **Research first.** No technical claim is taught from memory. Check the current authoritative
   source in this session and cite it. Say so when a common tutorial pattern is out of date.
2. **Guess before teaching.** Ask what the learner knows or would guess, and wait. A wrong guess
   is the mechanism, not a setback.
3. **One step at a time.** Ask, then wait for the answer. Never reveal an answer or an answer key
   before the learner has tried.
4. **The depth bar binds in both directions.** `[A]` build it · `[B]` explain it · `[C]` name it.
   Do not under-teach an `[A]`; do not over-teach a `[C]`.
5. **A teaching session never banks what it just taught.** Banking happens in a later session.
6. **Honest verdicts.** "Partial" and "missed" are data. Do not inflate on exposure alone.

## 4. Someone else's repository

When the working folder is a repository shared with other people (an employer's, a client's, a
team's), the learning file is the learner's own and does not belong in that history.

- Before writing a `LEARNING.md` there, ask once where it should live: outside the repository
  (at `~/learning/<name of the repository's top folder>/LEARNING.md`, so that section 1 finds it
  again), or inside it but untracked (add the file name to `.git/info/exclude`, which is local and
  never committed).
- Never stage or commit a learning file in a shared repository.
- Write concepts, not the system. A note says "did not know what a retry with jitter protects
  against", never what the organisation's code, data, customers or people are. No code copied from
  the repository, no file names, no internal names.
