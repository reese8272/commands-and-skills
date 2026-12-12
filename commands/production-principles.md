---
description: "Audit the shape of the code: SOLID, DRY, KISS, error-boundary layers and naming."
argument-hint: "[scope]"
context: fork
agent: general-purpose
model: opus
effort: high
background: false
---

# /production-principles

Audit the codebase against fundamental software engineering principles. This skill looks at the *shape* of the code — responsibilities, coupling, abstraction — not syntax or style (that's `/production-code`). If $ARGUMENTS is provided, scope to that file or module.

**Project specifics:** load the project profile, sections `Project` and `production-checks` (the steps are in `~/.claude/rules/registry.md`). Where the profile names a file, function, endpoint or command, use it as the concrete form of the generic check below.

## SOLID

### Single Responsibility
- [ ] Does each module / class have exactly one reason to change?
- [ ] Does each function do exactly one conceptual thing?
- [ ] Is business logic leaking into the HTTP/routing layer instead of living in a helper?
  - Example: computing a result inline in a request handler instead of calling a dedicated domain function

### Open/Closed
- [ ] Can new variants/types/config values be added without editing existing logic?
- [ ] Are conditionals like `if type == "X"` scattered through the code, or centralized in config/constants?

### Liskov Substitution
- [ ] Do any subclasses or implementations of a type break the contract of the parent? (Flag any `isinstance` / type-check branches that exist to work around a type violation)

### Interface Segregation
- [ ] Does any module import from another module and use only one function out of many? If so, consider whether the dependency is appropriate.
- [ ] Are typed schemas (Pydantic, Zod, serde, etc.) scoped to their use case (request, response, persisted row) or are they overloaded?

### Dependency Inversion
- [ ] Do handlers depend on concrete implementations (e.g., an external client/SDK called directly in the handler) or on abstractions?
  - For a small project, direct calls are acceptable — but flag if the same call pattern appears in 3+ places without extraction.

## DRY (Don't Repeat Yourself)

- [ ] Is any block of logic (≥3 lines that do the same thing) duplicated across files?
- [ ] Is a build/construction pattern (e.g. assembling the same request or payload) repeated where it should be one shared helper?
- [ ] Is a parse/extraction pattern (e.g. pulling and decoding a value out of a response) duplicated where it should be one shared helper?
- [ ] Are constants (weights, thresholds, defaults) defined in more than one place — including duplicated across languages?

## KISS (Keep It Simple)

- [ ] Are there abstractions that exist "for future use" with no current use case?
- [ ] Are there functions with more parameters than necessary?
- [ ] Is any data transformed through more steps than the problem requires?
- [ ] Is the simplest solution being used, or was complexity added that the acceptance criteria don't require?

## Error boundary discipline

Production systems handle errors at well-defined layers. Check:

| Layer | Responsibility | How to verify |
|---|---|---|
| Validation schemas | Reject invalid input shapes | Every endpoint/entry point validates its input |
| Handler | Catch upstream errors (external API, DB), return safe responses | Error handling wraps every external call |
| DB session/connection lifecycle layer | Open/commit/close connections safely | All DB access goes through the managed session/connection |
| Global handler | Catch anything that slipped through | A global exception handler registered at the app entrypoint |

- [ ] Is there a global exception handler registered? If not, unhandled errors leak a default 500 with a stack trace — flag this.

## Naming

- [ ] Are function names verbs that describe what they do (`compute_score`, `get_cached`, not `score` or `data`)?
- [ ] Are variable names self-documenting (no single-letter names outside loop indices)?
- [ ] Are constants `UPPER_SNAKE_CASE` and functions/variables `snake_case` (follow the language's idiomatic conventions — `camelCase`, etc.)?

## Output format

Group findings by principle. For each violation: `filename:line — principle — what the problem is and the simplest fix`. Flag anything that would make the codebase materially harder to extend or debug.
