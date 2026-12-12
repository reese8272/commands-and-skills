---
description: "Line-level code-quality audit: logging, types, magic values, resource lifecycle, leftovers, duplication, error handling."
argument-hint: "[scope]"
context: fork
agent: general-purpose
model: opus
effort: high
background: false
---

# /production-code

Audit the codebase for code quality against the project's engineering standards (CLAUDE.md). Read every source file in scope (whatever the project's language) before reporting. If $ARGUMENTS is provided, scope the audit to that file or directory.

**Project specifics:** load the project profile, sections `Project` and `production-checks` (the steps are in `~/.claude/rules/registry.md`). Where the profile names a file, function, endpoint or command, use it as the concrete form of the generic check below.

## Checks to run

### Logging
- [ ] No ad-hoc stdout printing used for logging (`print`, `console.log`, `fmt.Println`, etc.) — only a structured logger at the appropriate level (the language's logging library)
- [ ] All errors logged as error/exception events at error level; routine events at info level
- [ ] Logger initialized at module/file level, not per-function

### Type annotations
- [ ] Every function has a return type annotation (in languages that support it)
- [ ] Every function parameter has a type annotation
- [ ] Use the language's modern type-annotation syntax; avoid deprecated/legacy forms (e.g. in Python prefer `dict | None` / `list[str]` over `Optional[dict]` / `Dict[str, Any]`)

### Hardcoded values
- [ ] No magic numbers (non-obvious numeric literals without a named constant)
- [ ] No hardcoded strings that belong in config — config values like model names and URLs pinned to named constants, not inline
- [ ] Model names, endpoints, and similar config values pinned to named constants, not inline

### Resource lifecycle
- [ ] All DB connections/sessions acquired via a context manager or scoped lifecycle (the project's DB connection helper) — none opened without one
- [ ] All external SDK clients (LLM, payments, HTTP, etc.) are module-level singletons
- [ ] No per-request client instantiation

### Cleanliness
- [ ] No `TODO`, `FIXME`, `HACK`, or `XXX` comments
- [ ] No commented-out code blocks
- [ ] No debugger/REPL statements (`breakpoint()`, `pdb`, `ic()`, `debugger;`, etc.)
- [ ] No unused imports (scan import statements and verify each is actually used)

### DRY
- [ ] Is any function body duplicated (even partially) across files?
- [ ] Is any query / data-access call repeated verbatim in more than one place?
- [ ] Is any error-handling pattern copy-pasted instead of extracted?

### Function size and responsibility
- [ ] Are any functions longer than ~30 lines? (Flag for review — not always wrong, but usually a sign of multiple responsibilities)
- [ ] Does each function do exactly one thing?

### Error handling
- [ ] Are broad/catch-all exception handlers (e.g. bare `except Exception`) limited to top-level boundaries? Internal code should catch specific exceptions.
- [ ] Do all framework error responses use the correct HTTP status code (400, 401, 404, 422, 502)?
- [ ] Are upstream errors (external API, DB failures) caught and returned as safe 502/500 responses?

### HTTP status codes reference
| Situation | Code |
|---|---|
| Bad user input | 400 |
| Missing / invalid auth token | 401 |
| Valid token, insufficient permissions | 403 |
| Resource not found | 404 |
| Schema/validation failure | 422 (typical framework default) |
| Rate limit exceeded | 429 |
| Upstream API failure | 502 |
| Unexpected server error | 500 |

## Output format

List every file audited. For each violation, output: `filename:line — rule — description`. End with a count of violations per category. If $ARGUMENTS scopes the audit, only report on those files.
