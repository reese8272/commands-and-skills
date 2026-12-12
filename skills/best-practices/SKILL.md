---
name: best-practices
description: >-
  Engineering best-practices gate. Invoke in Phase 1 (CHECK) of every non-trivial
  decision — architecture, library, model, scoring math, security boundary, UX
  pattern — and whenever the user asks for "best practice", "the right way", a
  design review, or runs /best-practices. Operationalizes the One Rule: research
  the CURRENT industry standard first, never build from memory.
last_verified: 2026-06-09
---

<!-- This is the only copy. Project specifics come from the project profile
     (<project>/.claude/profile.md), never from a project copy of this skill: a project
     skill with the same name as a root skill does not run. run_layer0.py warns when
     last_verified is more than 90 days old; bump it when you re-verify the perishable sources. -->

# Best Practices

The One Rule: on every non-trivial decision we **research the current industry
standard FIRST and justify any deviation in the project's decision log (`DECISIONS.md`
at the project root, unless its profile names another).** This skill is how that rule is executed. Its value is
the *process*, not a snapshot of any year's opinions.

## Phase-1 procedure (run this before writing code)

1. **Name the decision.** What are we choosing — a library, a pattern, a model, a
   security boundary, a scoring formula, a data shape?
2. **Research it live.** Search and fetch the web (and use the `/claude-api` skill for any
   Anthropic SDK decision). Do not answer from memory — your training has a
   cutoff and these facts move. Look for: the current de-facto standard, the
   maintained options, known failure modes, and recent deprecations.
   Keep each query generic: the technology and the problem, never a client's name, a project's
   name or its code.
3. **Check it against this project.** Load the project profile, sections
   `Project` and `best-practices` (the steps are in `~/.claude/rules/registry.md`).
   It names the stack, the North Star or honesty constraints, the decision-log
   path and where the perishable facts live. With no profile, read the repo's
   manifest files (`package.json`, `pyproject.toml`, `requirements.txt`,
   `Cargo.toml`) or ask. Does the approach fit that stack and those goals?
4. **Write the CHECK brief** in this format:
   - **Approach:** [specific pattern]
   - **Why for this project:** [1–2 sentences]
   - **Industry standard checked:** [current best practice + source URL]
   - **Alternatives ruled out:** [what we considered]
   - **Good to go?** (When this skill is used from inside `/issue-workflow`, hand the findings back
     to its Phase 2, which presents its own brief and asks once; do not ask here as well.)
5. **On approval, if it diverges** from the PRD, prior decision, or named
   standard, add a dated entry to the project decision log with what / why /
   source / alternatives.

## Durable principles (evergreen — safe to apply from memory)

The long form of everything in this section, across 19 areas (design patterns,
OWASP, API and database design, cloud, testing, observability, concurrency, LLM
systems), is `${CLAUDE_SKILL_DIR}/references/full-reference.md`. Read the area
that applies when a question needs more than the summary below.

**DRY** — extract any logic used more than once; flag the second occurrence.
**SOLID** — single responsibility, open/closed, Liskov, interface segregation,
dependency inversion. **KISS** — simplest solution wins; no premature
abstraction; a >30-line function that does more than one thing probably splits.

**Production standards** (mechanically enforceable; see the `production-assessment`
skill for the Layer-0 harness):
- No hardcoded secrets; config via a typed settings loader; fail-fast on missing
  required values.
- Structured logging only, never `print()`/`console.log` in production paths; no
  PII, no tokens, no secrets in any log line.
- Validated request AND response models on every API endpoint; correct HTTP
  status codes; safe error messages (no stack traces, no DB errors, no internal
  detail leaked to clients).
- Per-tenant isolation enforced on every query touching tenant-scoped data —
  make it structural (RLS or a query helper that requires the tenant key), not
  vigilant.
- Parameterized SQL only; no string-built queries.
- Resource lifecycle: context-managed DB sessions; module-level singleton
  external clients (not per-request constructions); idempotent, retry-safe
  background jobs; temp files cleaned up in a `finally`.
- Types/annotations on every signature in any language that supports them.
- LLM SDKs: prompt caching where supported (split static/volatile blocks so the
  cached prefix is actually reused); token usage logged; structured output;
  explicit token limits; use the `/claude-api` skill for any Anthropic SDK code.
- No interface or response makes a guarantee the product cannot keep (no
  "viral", "guaranteed", "100%" claims if the underlying system is probabilistic).

## Where the PERISHABLE facts live (never restated here)

Perishable facts rot. Keep them out of this skill and in a single source the
project can update mechanically.

| Fact | Single source (typical) | How it stays fresh |
|---|---|---|
| LLM model id, tool/feature version | typed settings file (e.g. `config.py`, `app/config.ts`) | verify against live catalog via `/claude-api` before launch |
| Library / dep versions | lockfile (`requirements.txt`, `package-lock.json`, `Cargo.lock`) | dependency audit (`pip-audit`, `npm audit`, `cargo audit`) + scheduled bump |
| "Current best library for X" | not stored — researched per decision | a live web search in Phase 1, recorded in the decision log |

If you find a perishable fact hardcoded in code or restated in a skill, that's a
finding: hoist it to its single source.

## Cadence

- **Every non-trivial issue/PR:** Phase-1 procedure above.
- **Quarterly (or when `last_verified` is stale):** re-verify the perishable
  sources with a live web search (or the deep-research skill), then bump `last_verified` in this
  file and in `production-assessment/SKILL.md`. The `run_layer0.py` freshness
  gate surfaces staleness.
