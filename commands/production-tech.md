---
description: "Audit infrastructure and deployment: database, hosting, CI/CD, health checks, performance."
argument-hint: "[scope]"
context: fork
agent: general-purpose
model: opus
effort: high
background: false
---

# /production-tech

Audit the infrastructure and deployment configuration of this project against production standards. Read `docs/SOT.md`, `docs/SAAS_ROADMAP.md`, and the current file structure before starting.

**Project specifics:** load the project profile, sections `Project` and `production-checks` (the steps are in `~/.claude/rules/registry.md`). Where the profile names a file, function, endpoint or command, use it as the concrete form of the generic check below.

## Checks to run

### Database
- [ ] Is the database a good fit for the project's concurrency and scale needs? Flag mismatches. For example, if the project uses SQLite, note that SQLite cannot handle concurrent writes at scale — recommended path is a networked DB like Postgres (via Supabase, Railway, or Render).
- [ ] Is connection pooling configured where the DB supports it? (Required for networked DBs like Postgres; embedded DBs like SQLite are single-connection.)
- [ ] Are DB-specific durability/concurrency settings enabled? (E.g. if the project uses SQLite, verify WAL mode is enabled on every connection — check the DB module.)
- [ ] Are there automated, tested backups? Verify the backup strategy exists and is documented.

### Hosting & deployment
- [ ] Is the app exposed via a dev tunnel (Cloudflare Tunnel, ngrok)? This is not acceptable for production — flag as BLOCKED.
- [ ] Is there a deploy manifest (`Procfile`, `Dockerfile`, or host-specific config file) for deployment?
- [ ] Is there a staging environment separate from production?
- [ ] Are all secrets in environment variables, never in code or config files?
- [ ] Is the environment/secrets file (e.g. `.env`) in `.gitignore`, with only a committed example template (e.g. `.env.example`) checked in? Verify by running `git check-ignore .env`.

### CI/CD
- [ ] Is there a CI config (`.github/workflows/`, `.gitlab-ci.yml`, etc.)?
- [ ] Does the project's test command (`pytest`, `npm test`, `go test`, `cargo test`, etc.) run on every push?
- [ ] Is the lockfile (`requirements.txt`, `package-lock.json`, `Cargo.lock`, etc.) committed, and does CI run a dependency audit tool (`pip-audit`, `npm audit`, `cargo audit`, etc.)?
- [ ] Is deployment to staging/prod automated or documented?

### Health check
- [ ] Does `GET /health` verify database connectivity (not just return `{"status": "ok"}`)?
- [ ] Is `/health` excluded from auth requirements so monitoring tools can reach it?

### Performance
- [ ] Are there per-user rate limits on expensive/compute-heavy endpoints?
- [ ] Is the result cache being used effectively? Check cache hit/miss ratio in logs.
- [ ] Are external SDK/API clients (LLM, payments, HTTP, etc.) module-level singletons (not created per-request)?
- [ ] Is the project's DB connection/session acquired via a context manager / scoped lifecycle (not leaked or held open across requests)?

## Output format

Report each check as PASS / FAIL / NOT APPLICABLE with a one-line note on what to do for each FAIL. Group by section. End with the highest-severity finding.

Scope, when one was given: $ARGUMENTS
