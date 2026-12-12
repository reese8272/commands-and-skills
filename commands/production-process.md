---
description: "Audit development process health from the project's state, decision and issue docs, git history and test hygiene."
argument-hint: "[scope]"
context: fork
agent: general-purpose
model: opus
effort: high
background: false
---

# /production-process

Audit the project's development process health. Read `docs/PROJECT_STATE.md`, `docs/SOT.md`, `docs/DECISIONS.md`, `docs/issues.md`, and run `git log --oneline -20` before starting.

**Project specifics:** load the project profile, sections `Project` and `production-checks` (the steps are in `~/.claude/rules/registry.md`). Where the profile names a file, function, endpoint or command, use it as the concrete form of the generic check below.

## Issue workflow (Check → Approve → Build → Review)

Every issue must clear all four phases before being closed. Audit recently closed issues:

- [ ] Was each issue researched before implementation began? (Check → Approve)
- [ ] Was implementation code written alongside tests, not after?
- [ ] Was the full test suite run and passing before the issue was closed?
- [ ] Were all acceptance criteria checked off in `docs/issues.md`?

## Documentation currency

- [ ] `docs/SOT.md` reflects the actual current file structure and API surface (no phantom files, no missing routes)
- [ ] `docs/PROJECT_STATE.md` is up to date — matches the actual issue completion status
- [ ] `docs/DECISIONS.md` has an entry for every deviation from the PRD or issues spec
- [ ] `docs/issues.md` has all acceptance criteria checked off for every closed issue
- [ ] No `TODO` or "TBD" left in any doc file

## Phase 4 hygiene checklist (run before closing any issue)

**Resource lifecycle**
- [ ] All DB access goes through the project's DB connection/session acquired via a context manager or scoped lifecycle, never an ad-hoc connection that escapes cleanup
- [ ] External clients are module-level singletons (LLM, payments, HTTP SDKs)
- [ ] Temp files and test resources cleaned up after use

**Path and config safety**
- [ ] All file paths are resolved relative to the source/package root, never the current working directory (e.g. `Path(__file__).parent / ...`)
- [ ] New config values are in the committed example env template with a description
- [ ] Nothing new that belongs in `.gitignore` is left unignored

**Code cleanliness**
- [ ] No `TODO`, commented-out blocks, or leftover debug statements
- [ ] No logic duplicated from an existing function
- [ ] Every new function has a type signature

**Docs**
- [ ] `docs/SOT.md` updated if stack, schema, or file structure changed
- [ ] `docs/DECISIONS.md` updated if implementation diverged from the issue or PRD

## Test suite health

- [ ] Run the project's test command (`pytest`, `npm test`, `go test`, `cargo test`, etc.) — all tests must pass before any issue is closed
- [ ] Every new endpoint or function added in the last 3 issues has at least one test
- [ ] No tests are marked `skip` or `xfail` (or the equivalent) without a documented reason and removal condition
- [ ] Integration tests hit a real (temp/disposable) test database, not mocks (check the test fixtures/setup)

## Git hygiene

- [ ] No secrets in git history (`git log --all --full-history -- .env`)
- [ ] Commit messages describe *why*, not just *what*
- [ ] No force-pushes to main without explicit justification

## When to create a DECISIONS.md entry

Create an entry any time:
- Implementation diverges from what the issue spec says
- A library or pattern is chosen over a well-known alternative
- Something is explicitly descoped
- A bug or external constraint forces a different approach than planned

Do NOT create entries for: routine implementation choices, things already in the PRD verbatim, or decisions with no meaningful alternatives.

## Output format

Report each check as PASS / FAIL / UNKNOWN. For FAILs, be specific: which issue, which doc, which line. Flag anything that would block a new issue from starting at the top.

Scope, when one was given: $ARGUMENTS
