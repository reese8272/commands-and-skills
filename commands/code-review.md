---
description: Review a change as a senior engineer would, for correctness, maintainability and production-readiness. Reads only; changes nothing.
argument-hint: "[base ref or file paths]"
---

Review the change as a senior engineer would — not just for correctness, but for maintainability, clarity, and production-readiness.

## What to review

- With an argument: that diff (`git diff <base>...HEAD`) or those files.
- With none, in a git repository: the current branch against the repository's default branch
  (`git symbolic-ref --short refs/remotes/origin/HEAD`; if that fails, `origin/main` or
  `origin/master`, whichever exists), together with any uncommitted change, new files included
  (`git status --porcelain` lists them). On the default branch itself that is the uncommitted
  change alone. If there is no change, or no default branch can be found, say so and ask what to
  review.
- With no git history: the files changed in this conversation; ask if that is not clear. In a
  subagent there is no conversation to ask: end with the question.

Review the changed lines and what they touch. This is a read: change no file, even to fix what you find.

## Review Dimensions

**Correctness**
- Does the code do what it claims to do?
- Are edge cases handled (empty input, None, unexpected types, network failures)?
- Are there off-by-one errors, race conditions, or logic gaps?

**Clarity**
- Can someone unfamiliar with this code understand it in 5 minutes?
- Are names (variables, functions, classes) accurate and descriptive?
- Is anything doing too much? Should anything be broken up?

**Robustness**
- What happens when this fails? Is the failure visible and recoverable?
- Are errors handled specifically, or swallowed silently?
- Is logging present where it matters?

**Idiomatic quality**
- Is the code idiomatic for its language? Would a fluent developer in that language feel at home?
- Are there unnecessary loops, redundant conditionals, or missed standard-library tools?

**Layering (for any framework-backed project)**
- Are request/route handlers thin, with business logic in the right layer?
- Are state/data schemas typed and minimal — no bloat?
- Is any persistence, retrieval, or generation logic leaking across layer boundaries it shouldn't cross?

**Tests and safety**
- Is the changed behaviour tested, and would those tests fail without the change?
- Any secret in code or logs, unvalidated input at a boundary, or missing permission check? (A full
  security pass is `/security-review`; a full list of untested behaviour is `/test-gaps`.)

## Output Format

**Must fix** — Bugs, logic errors, or anything that will cause production problems.
**Should fix** — Clarity or robustness issues worth addressing before merge.
**Consider** — Low-priority improvements or stylistic suggestions. Not blocking.
**What's solid** — Specific things done well. Be concrete, not generic.

Give each finding as `file:line`, what is wrong, and what would fix it. End with one line:
`VERDICT: must fix before merge | fine to merge with the should-fixes noted | fine to merge`.

## Rules
- Be specific. Reference the function or line being discussed.
- Prioritize ruthlessly. Not everything needs to be in "must fix."
- If the code is genuinely good, say so. Don't manufacture criticism.
