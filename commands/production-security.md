---
description: "Security audit: secrets, auth, input validation, headers, CORS, webhooks, dependencies, error exposure."
argument-hint: "[scope]"
context: fork
agent: general-purpose
model: opus
effort: high
background: false
---

# /production-security

Audit this project's security posture against production standards. Read the auth module, the app entrypoint, and the route/handler layer before starting. Check the dependency lockfile (`requirements.txt`, `package-lock.json`, `Cargo.lock`, etc.) for dependency versions.

**Project specifics:** load the project profile, sections `Project` and `production-checks` (the steps are in `~/.claude/rules/registry.md`). Where the profile names a file, function, endpoint or command, use it as the concrete form of the generic check below.

## Checks to run

### Secrets management
- [ ] Are any API keys, tokens, secrets, or passwords hardcoded in source files? (`grep -rn "sk-\|secret\|password\|api[_-]key\|token" .` — scan source for literal credentials)
- [ ] Is the environment/secrets file (e.g. `.env`) in `.gitignore`? (`git check-ignore .env`)
- [ ] Is a committed example template (e.g. `.env.example`) present with key names but no values?
- [ ] Are secrets loaded from environment/secrets manager, never as string literals?

### Authentication
- [ ] Do session tokens (JWT or equivalent) have an expiry (e.g. the JWT `exp` claim)? What is the configured TTL? Is there a refresh/rotation flow? If not, users get hard-logged-out — flag as a gap.
- [ ] Are passwords hashed with a slow adaptive password hash (bcrypt, argon2, scrypt) at a sane work/cost factor?
- [ ] Is there a minimum password length enforced server-side?
- [ ] Does the login endpoint return the same error for "user not found" and "wrong password" (no user enumeration)?

### Input validation
- [ ] Does every state-changing endpoint (POST/PUT/PATCH/DELETE) use a typed validation schema (Pydantic, Zod, serde, etc.)? List any that don't.
- [ ] Are string lengths bounded on user-supplied string fields?
- [ ] Are SQL queries parameterized everywhere? (scan data-access code for string-interpolated queries — look for query strings built via concatenation or interpolation)

### HTTP security headers
- [ ] Are the following headers set on every response?
  - `Strict-Transport-Security` (HSTS)
  - `X-Content-Type-Options: nosniff`
  - `X-Frame-Options: DENY`
  - `Content-Security-Policy`
  - `Referrer-Policy: no-referrer`
- [ ] If not, a middleware layer in the app entrypoint can add all of them in ~10 lines.

### CORS
- [ ] Is `ALLOWED_ORIGINS` set to `*`? This must be changed to the exact production domain before launch.
- [ ] Are only necessary HTTP methods listed in `allow_methods`?

### Webhook security
- [ ] Are inbound webhook signatures (HMAC) verified before processing? Unsigned or invalid events must return 400. (e.g. Stripe's `Stripe-Signature` header verified via `stripe.Webhook.construct_event()`.)

### Dependencies
- [ ] Run the dependency audit tool (`pip-audit`, `npm audit`, `cargo audit`, etc.) and report any CVEs in installed packages.
- [ ] Are all dependencies pinned to exact versions in the dependency lockfile?

### Error exposure
- [ ] Do error responses expose stack traces, internal paths, or DB error messages to clients?
- [ ] Are all 5xx responses returning generic messages (no internal detail)?

## OWASP Top 10 quick check
| Risk | Status | Notes |
|---|---|---|
| A01 Broken Access Control | ? | Check: can user A read user B's saved results? |
| A02 Cryptographic Failures | ? | adaptive hash for passwords, signed tokens (HS256/RS256, etc.) — check key strength |
| A03 Injection | ? | SQL parameterized? No shell exec? |
| A05 Security Misconfiguration | ? | CORS *, missing headers, debug mode |
| A07 Identification & Auth Failures | ? | JWT expiry, no refresh, user enum |

## Output format

Report each check as PASS / FAIL / UNKNOWN. For FAILs, name the exact file and line to fix. Flag any BLOCKED items (must fix before public traffic) at the top.

Scope, when one was given: $ARGUMENTS
