---
description: "Full production-readiness audit across infrastructure, security, code, principles and process, with a verdict."
argument-hint: "[scope]"
context: fork
agent: general-purpose
model: opus
effort: high
background: false
---

# /production-standard

Run a full production-readiness audit across all five dimensions. For each area, report: what passes, what is missing or broken, and the specific fix needed. Be explicit — name the file and line where action is required.

**Project specifics:** load the project profile, sections `Project` and `production-checks` (the steps are in `~/.claude/rules/registry.md`). Where the profile names a file, function, endpoint or command, use it as the concrete form of the generic check below.

## What to audit

### 1. Tech (`/production-tech`)
- Database: if a single-writer DB (e.g. SQLite) is used where concurrent writes are needed, flag it.
- Hosting: is the app exposed via a dev tunnel (Cloudflare Tunnel, ngrok, etc.) or running on a real host?
- Backups: is there an automated backup strategy for the database?
- CI/CD: are tests run automatically on push? Is deployment automated?
- Staging: is there a staging environment separate from production?
- Health check: does `/health` verify DB connectivity, or just return 200?

### 2. Security (`/production-security`)
- Secrets: are any secrets hardcoded or committed?
- HTTP headers: are HSTS, X-Frame-Options, X-Content-Type-Options, CSP present?
- CORS: is `ALLOWED_ORIGINS=*` in use? It must be locked to the production domain before launch.
- Auth: do session tokens (JWT or equivalent) have expiry? Is there a refresh flow? Are passwords strength-validated?
- Input validation: are all user inputs validated at the boundary (typed validation schemas — Pydantic, Zod, serde, etc. — on every endpoint)?
- Dependencies: run the dependency audit tool (`pip-audit`, `npm audit`, `cargo audit`, etc.) and report any known vulnerabilities.
- Webhook signatures: do all inbound webhooks verify signatures (HMAC) — Stripe, etc.?

### 3. Code quality (`/production-code`)
- No ad-hoc stdout printing for logging (`print`, `console.log`, etc.) — use a structured logger
- Type annotations on every signature (in languages that support them)
- No hardcoded values (magic numbers, API keys, config strings)
- No TODO / commented-out / debug code in the working tree
- All DB connections go through the project's connection/session via a context manager or scoped lifecycle
- External SDK/API clients (LLM, payments, HTTP) are module-level singletons, not per-request
- No logic duplicated across files

### 4. Engineering principles (`/production-principles`)
- Single Responsibility: do any functions exceed ~30 lines or do more than one conceptual thing?
- DRY: is any logic copy-pasted across files?
- Error handling: are errors caught at the right boundary and returned as safe HTTP responses?
- Status codes: are the correct HTTP codes used (400 bad input, 401 unauth, 404 not found, 422 validation, 502 upstream)?
- Logging levels: are errors logged at ERROR, warnings at WARNING, routine events at INFO?

### 5. Process (`/production-process`)
- Is `docs/SOT.md` current with the actual file structure and API surface?
- Is `docs/DECISIONS.md` updated for every deviation from the PRD?
- Is `docs/PROJECT_STATE.md` current?
- Are all acceptance criteria checked off for closed issues?
- Is the full test suite passing?
- Are all new features covered by at least one test?

## Output format

For each area, output a table:

| Check | Status | Action required |
|---|---|---|
| No hardcoded secrets | PASS | — |
| HTTP security headers | FAIL | Add security-header middleware at the app entrypoint |

Finish with a one-line verdict: **READY**, **NEEDS WORK**, or **BLOCKED** (blocked = a hard blocker that must be fixed before any public traffic).

Scope, when one was given: $ARGUMENTS
