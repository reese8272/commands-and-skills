---
name: root-cause
description: >-
  Find the real cause of a failure before changing any code to make it pass. Use when a test fails
  for a reason that is not understood, an error cannot be explained, a fix did not hold, or the same
  problem has come back. Checks the issues log first, works up the debug ladder one rung at a time,
  and stops after three failed fixes.
---

# root-cause: no fix before the cause is known

A fix made before the cause is known hides the problem or moves it. This skill is for the agent's own
debugging. (`/find-the-bug` is the coaching version, where the developer does the finding.)

## 1. Look it up first

Search the issues log for the symptom before anything else:
`grep -i -F "<the exact error text, or a distinctive part of it>" ~/.claude/ISSUES_LOG.md`

A match gives the recorded cause and the hypotheses already ruled out. Start from there and say so.

## 2. State the failure exactly

Before any theory, write down the exact error text (with any credential in it replaced by
`<redacted>`), the command that produced it, what was expected, and what changed last. Do not
reproduce it yet: reading comes first.

## 3. Climb one rung at a time

Stay on the lowest rung that can settle the question, and climb only when it did not:

1. Read the code and the state: the failing line, its inputs, the last change to that path.
2. Reproduce locally, once, with the smallest input that still fails. If it will not reproduce, say
   that; do not go on as if it had. If it happens only live, do not trigger it again: that is rung 4.
3. A confined live check: read-only, through the public surface.
4. A live test. It can change something outside this machine, so it needs the owner's yes first.

## 4. One hypothesis, one check

- Say the hypothesis in one sentence, and the observation that would prove it wrong.
- Make that one observation. Do not change code to see what happens.
- Wrong: write it down as ruled out, with the evidence, and form the next one.
- Right: only now write the fix, with a test that fails without it.

## 5. Stop after three

After three fixes that did not hold, stop; do not try a fourth. Tell the owner what is known, the
three fixes tried and why each failed, and what the failures suggest about the design (a wrong assumption, a missing
boundary, the wrong layer). Ask how to proceed.

## 6. Afterwards

- Run the whole suite, not only the test that failed.
- Check that the feature works, not that the error is gone: a silenced error and a passing mock both
  hide a broken feature.
- If the obvious hypothesis was wrong, record the problem with `/log-issue`.

## Never

- Loosen, skip or delete a test to get to green.
- Catch an error to make it disappear.
- Print or log a credential while inspecting state; refer to it by name.
