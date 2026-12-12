---
name: "defend"
description: Check-in that makes Reese explain and defend the code from the current work before it ships. Use when he invokes defend, and offer it once when he asks to commit, open a PR, or wrap up a session. Use "defend review" to drill open gaps. Not a code-quality review.
---

# Defend

Purpose: Reese ships a lot of AI-generated code. This check-in makes sure he can
explain, justify, and stress-test what he is about to ship. It is a 10-minute
gate, not a lecture. He answers first. You teach second.

## Invoking

Works the same in both tools. In Codex, mention the skill as `$defend` (or pick
it from `/skills`). In Claude Code, type `/defend`. Add the word `session` or
`review` after it to pick a mode.

## Modes

- defend (default): run on the staged diff. If nothing is staged, use the
  uncommitted changes. If there are none, use what was built this session.
- defend session: run at the end of a session on everything built in it.
- defend review: no code involved. Drill open items from GAPS.md.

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
5. Time-box the whole check-in to about 10 minutes. Depth over coverage.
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
  solid count: 0
```

Project tag is one of: work, client-a, client-b, personal.

HARD RULE for the log: concepts only. Never write code, file names, repo
names, client names, data, or anything specific to an employer's or client's
system. "Did not understand exponential backoff with jitter" is fine. Anything
that describes what the employer's system does is not.

End with one line: the verdict, plus the count of gaps logged.

## Procedure (review mode)

1. Read GAPS.md. Take up to 5 open items, oldest first.
2. For each one, ask a fresh question on that concept. Do not reuse the
   original wording. Prefer "explain it to a senior reviewer" or "when would
   this be the wrong choice".
3. Grade Solid, Shaky, or Missed. On Solid, add 1 to the solid count. On
   anything else, explain briefly and reset the count to 0.
4. Check the item off only when the solid count reaches 2 on two different
   days.
5. Finish with: items cleared, items still open, and the single concept that
   most needs a blank-file rebuild this week.
