---
description: List behaviour a change alters that no test covers, ranked by how much it matters, and errors the change swallows. Reads only; changes nothing.
argument-hint: "[base ref] [repository folder]"
context: fork
agent: general-purpose
model: opus
effort: high
background: false
---

Find what a change does that no test would catch. This is a read: change no file and write no test.

Base ref, then the repository folder if it is not the current one (use `git -C <folder>`): $ARGUMENTS

## What to read

- With a base ref: `git diff <base>...HEAD`. With none: the current branch against the repository's
  default branch (`git symbolic-ref --short refs/remotes/origin/HEAD`; if that fails, `origin/main`
  or `origin/master`, whichever exists). Either way, add any uncommitted change, new files included
  (`git status --porcelain` lists them). If there is no change, or no default branch can be found,
  say so and end there; do not report "none found" for a diff you could not find.
- Then the tests that already touch the changed code. Read them; run the suite only if asked.
- With no git history, say so and end by asking which files changed.

## What to look for

1. **Behaviour with no test.** For each behaviour the change adds or alters (a branch, a boundary, an
   error path, a permission check, a data shape): is there a test that would fail if it broke? A test
   that runs the line without checking the result does not count.
2. **Tests that cannot fail.** A new or changed test that would still pass with the change undone,
   that only checks a mock it set up itself, or that asserts nothing.
3. **Swallowed errors.** A new handler that discards an error, a fallback value that hides a failure,
   an error that is logged and passed over where the caller needs to know.

Keep to the Pareto rule: the core path of each changed unit, the boundary values correctness rests
on, and error handling at the edge of the system. Do not ask for a test of every permutation, of an
implementation detail, or of what the language already guarantees.

## Output

One line per gap:
`G<n> | high|medium|low | <file:line> | <the untested behaviour or swallowed error> | <the test that would catch it>`

Rank by what breaks for a user if it is wrong: high (lost data, a security boundary, money, a wrong
result shown as right), medium (a visible failure), low (cosmetic or unlikely).

End with one line: `VERDICT: gaps that should block | gaps worth a test | none found`. If there are
none, say so; do not invent one.
