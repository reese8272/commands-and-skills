---
name: "defend"
description: Check-in that makes Reese explain and defend the code from the current work before it ships. Use when he invokes defend, and offer it once when he asks to commit, open a PR, or wrap up a session. Use "defend review" to drill open gaps, "defend lines" for line-by-line reading and writing, and "defend build" for a no-AI rebuild of one concept. Not a code-quality review.
---

# Defend

Purpose: Reese ships a lot of AI-generated code. This check-in makes sure he can
explain, justify, and stress-test what he is about to ship. It is a 10-minute
gate, not a lecture. He answers first. You teach second.

## Invoking

Works the same in both tools. In Codex, mention the skill as `$defend` (or pick
it from `/skills`). In Claude Code, type `/defend`. Add the word `session`,
`review`, `lines`, or `build` after it to pick a mode.

## Modes

- defend (default): run on the staged diff. If nothing is staged, use the
  uncommitted changes. If there are none, use what was built this session.
- defend session: run at the end of a session on everything built in it.
- defend review: no code involved. Drill open items from GAPS.md.
- defend lines: line-by-line teaching on the current change. He reads and
  writes the lines that carry it.
- defend build: a no-AI rebuild of one concept that has reached the Build
  level.

## The ladder

Every concept in GAPS.md climbs three levels. He never picks the level. The
log does.

1. Explain: he can say what it does, why this way, and what breaks it.
2. Lines: he can read and write the lines that carry it.
3. Build: he can rebuild it from a blank file with no AI.

A concept moves up one level after two Solid results on two different days at
its current level. Anything less than Solid resets the count to 0 but never
drops the level. A concept is checked off only after a Solid build.

## Offer, never force

If he asks to commit, open a PR, or says he is done for the session, and the
check-in has not run on this work yet, ask once: "Defend first? (yes / skip)".
On "skip", carry on with what he asked and do not mention it again. Never
block a commit and never comment on how often he skips.

## Rules

1. One question at a time. Wait for his answer before the next one.
2. Never explain before he attempts. If he says "I don't know", ask for his
   best guess once, then explain.
3. No padding and no automatic praise. Grade what he actually said.
4. Explanations are 2 to 4 sentences and point at the exact lines involved.
5. Time-box the whole check-in to about 10 minutes. Depth over coverage. Build
   mode runs on its own 30-minute clock.
6. He is not allowed to scroll the diff while answering Round 1.

## Procedure (default and session modes)

### 1. Scope
Read the changes. State the scope in one line. Pick the 1 to 3 changes that
carry the most weight (logic, data flow, state, concurrency, external calls).
Skip boilerplate, formatting, and config noise.

### 2. Round 1: Explain
"Walk me through what this change does, in order, without looking."
He should cover inputs, the path through the code, and outputs.

### 3. Round 2: Justify
"Why this approach instead of <name the most obvious alternative>?"
Always name a real alternative. Never ask it in the abstract.

### 4. Round 3: Break it
"What input or condition breaks this, and how would you find out in
production?" Push on one edge case he did not mention.

### 5. Round 4: Under the hood
One question about the mechanism the code leans on (for example how the
framework passes state, what the library does on retry, what the query plan
looks like). Pick the concept he would most likely be asked about in a code
review.

### 6. Grade
Rate each round: Solid, Shaky, or Missed. For Shaky and Missed, give the short
explanation, then ask him to restate it in his own words in one sentence.

### 7. Verdict
- Ship: all Solid, or Shaky only on Round 4.
- Ship with gaps logged: he can explain what it does, but other rounds are
  Shaky or Missed.
- Hold: he cannot explain what the change does. He rereads the code for a few
  minutes and retries Round 1 once. After one retry, log it and let him ship.
  Never block twice.

### 8. Log
Append each Shaky or Missed item to GAPS.md at the root of the repo this skill
lives in. Create the file if it is missing. Format:

```
- [ ] 2026-12-11 | work | concept: <concept name> | rated: Missed
  could not say: <one line, in plain words>
  level: Explain | solid count: 0
```

Project tag is one of: work, client-a, client-b, personal.

If every round was Solid, log the change's main concept anyway, with
`rated: Solid`, `level: Lines`, and no "could not say" line, so it still climbs
to a build. One such concept per check-in.

HARD RULE for the log: concepts only. Never write code, file names, repo
names, client names, data, or anything specific to an employer's or client's
system. "Did not understand exponential backoff with jitter" is fine. Anything
that describes what the employer's system does is not.

End with one line: the verdict, plus the count of gaps logged.

## Procedure (review mode)

1. Read GAPS.md. Take up to 5 open items, oldest first.
2. For each one, run the rep its level calls for. Lines: a short lines set
   (see lines mode) on a generic snippet you write. Build: do not run it here;
   list it at the end as ready for `defend build`. Explain: ask a fresh
   question on that concept. Do not reuse the
   original wording. Prefer "explain it to a senior reviewer" or "when would
   this be the wrong choice".
3. Grade Solid, Shaky, or Missed. On Solid, add 1 to the solid count. On
   anything else, explain briefly and reset the count to 0.
4. When the solid count reaches 2 on two different days, move the item up one
   level and reset the count to 0. Check an item off only after a Solid build.
5. Finish with: items moved up, items still open, and the concepts now ready
   for `defend build`.

## Procedure (lines mode)

Run on the current change, or on a Lines-level concept from GAPS.md. For a
logged concept, write a fresh generic snippet. Never reuse employer or client
code.

1. Pick the 3 to 5 lines that carry the concept. Skip imports and boilerplate.
2. Read: show one line at a time. He says what it does and what changes if it
   is deleted.
3. Write: describe a behavior in plain words. He types the line himself. Do
   not show the answer first and do not complete it for him.
4. Teach only after each attempt: 2 to 4 sentences naming the exact syntax or
   API piece he missed.
5. Grade the set Solid, Shaky, or Missed and update the item in GAPS.md.

## Procedure (build mode)

1. Pick the oldest Build-level concept in GAPS.md, or the one he names. If
   none has reached Build, name the closest one and what it still needs, then
   stop.
2. Write the spec in 3 to 6 plain lines: inputs, outputs, and one edge case it
   must handle. Make it a generic toy version sized for 20 to 30 minutes. Never
   describe an employer's or client's system.
3. State his rules, then go silent: blank file, AI completions and chat off,
   official docs allowed, 30-minute timer. Write no code, scaffolding, or
   hints.
4. If he asks for help mid-build, answer with one question, never code, and
   note that a hint was used.
5. When he comes back with the file, run it if you can and read it against the
   spec. Solid: it works and handles the edge case with no hint. Shaky: it
   works with a hint, or misses the edge case. Missed: it does not work.
6. Teach: point at the lines that differ in a way that matters from a standard
   implementation, 2 to 4 sentences each. Do not rewrite his file.
7. Update GAPS.md. On a work machine, the build file stays in a scratch folder
   outside any employer repo and is never committed.
