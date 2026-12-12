# Best-practices reference

The long-form reference for the `best-practices` skill: industry-standard practice across
19 areas. Durable principles only; anything that moves (versions, model ids, the current best
library) is researched live per the skill's Phase-1 procedure.

---

## 1. Core Engineering Principles

### SOLID
- **S — Single Responsibility**: A class or function should have one reason to change. If you need "and" to describe what it does, split it.
- **O — Open/Closed**: Open for extension, closed for modification. Add behavior via composition, inheritance, or parameters — not by editing existing logic.
- **L — Liskov Substitution**: Subtypes must be fully substitutable for their base types. If you override a method and break the parent's contract, you've violated this.
- **I — Interface Segregation**: Don't force a class to implement methods it doesn't use. Prefer narrow, focused interfaces over fat ones.
- **D — Dependency Inversion**: Depend on abstractions, not concrete implementations. Pass dependencies in — don't construct them inside the class.

### DRY (Don't Repeat Yourself)
Extract any logic used more than once. The right unit of extraction is the concept, not the code — if two blocks do the same thing with different variable names, they're duplicates.

### KISS (Keep It Simple)
The simplest solution that satisfies the requirement is the correct one. Complexity is a debt that compounds. Prefer boring, readable code over clever code.

### YAGNI (You Aren't Gonna Need It)
Don't build for imagined future requirements. Three similar cases do not justify an abstraction if you don't know what the fourth will look like. Build what's needed; refactor when the pattern is clear.

### SoC (Separation of Concerns)
Each layer owns one concern: routing owns HTTP, service layer owns business logic, data layer owns persistence. Nothing leaks across. A route handler that does DB queries is a SoC violation.

### Law of Demeter
A method should only call methods on: itself, its parameters, objects it creates, or its direct components. `a.getB().getC().doThing()` is a smell — you're navigating structure you shouldn't know about.

---

## 2. OOP & Design Patterns

### Composition Over Inheritance
Prefer composing behavior from small pieces over deep inheritance hierarchies. Inheritance exposes internals; composition is more flexible and testable.

### Creational Patterns
- **Factory / Factory Method**: When object creation logic is complex or the concrete type varies.
- **Builder**: When constructing objects with many optional parameters. Avoids telescoping constructors.
- **Singleton**: Use sparingly — only for true global state (loggers, connection pools). Test it by injecting the instance, not by calling `getInstance()` everywhere.
- **Dependency Injection**: Prefer constructor injection. Makes dependencies explicit and makes testing straightforward.

### Structural Patterns
- **Adapter**: Wraps an incompatible interface to match what callers expect. Useful at integration boundaries.
- **Decorator**: Adds behavior without modifying the original. Better than subclassing for cross-cutting concerns.
- **Facade**: Provides a simplified interface to a complex subsystem. Use at service layer boundaries.
- **Proxy**: Intercepts calls to control access, add caching, or add logging without changing the target.

### Behavioral Patterns
- **Strategy**: Encapsulate interchangeable algorithms behind a common interface. Pass the strategy in; don't branch on type.
- **Observer**: Decouple event producers from consumers. Pub/sub, event emitters, reactive streams.
- **Command**: Encapsulate a request as an object. Enables undo, queuing, and logging.
- **Repository**: Abstracts data access. Business logic works against an interface; the implementation can swap (DB, cache, API).
- **Template Method**: Define an algorithm skeleton in a base class; subclasses fill in the steps.

### Architectural Patterns
- **Layered / N-Tier**: Presentation → Application/Service → Domain → Data. Dependencies point downward only.
- **Hexagonal (Ports & Adapters)**: Core domain knows nothing about the outside world. Adapters translate. Makes core logic trivially testable.
- **CQRS**: Separate the read model from the write model. Useful when reads and writes have very different performance or complexity profiles.
- **Event Sourcing**: Store state changes as events, not current state. Enables replay, audit, and temporal queries. High complexity — don't default to this.
- **MVC / MVVM / MVP**: Standard UI separation. MVC: Controller coordinates. MVVM: ViewModel exposes bindable state. Use the one your framework expects.

---

## 3. Security

### OWASP Top 10 (current)
1. **Broken Access Control** — Enforce authorization on every request, server-side. Never trust the client.
2. **Cryptographic Failures** — Never store plaintext passwords. Use bcrypt/argon2. TLS everywhere. Don't roll your own crypto.
3. **Injection (SQL, Command, LDAP)** — Parameterized queries always. Never interpolate user input into queries or shell commands.
4. **Insecure Design** — Threat-model before you build. Rate limit, account lockout, and minimal privilege are design decisions, not afterthoughts.
5. **Security Misconfiguration** — Disable debug endpoints in production. Restrict CORS. Set security headers. Remove default credentials.
6. **Vulnerable and Outdated Components** — Pin dependencies and audit regularly (`pip audit`, `npm audit`).
7. **Identification and Authentication Failures** — Short-lived tokens. Refresh rotation. MFA for sensitive actions. Secure password reset.
8. **Software and Data Integrity Failures** — Verify signatures on packages and CI artifacts. Don't blindly trust CDN scripts.
9. **Security Logging and Monitoring Failures** — Log authentication events, access control failures, and input validation failures. Alert on anomalies.
10. **SSRF (Server-Side Request Forgery)** — Validate and allowlist URLs before making server-side HTTP requests.

### General Security Rules
- **Secrets management**: `.env` only, never committed. Use a secrets manager in production (Vault, AWS Secrets Manager, etc.).
- **Least privilege**: Every service, user, and API key should have only the permissions it needs — nothing more.
- **Defense in depth**: Don't rely on one control. Layer authentication, authorization, input validation, and rate limiting.
- **Input validation**: Validate at system boundaries. Use type-safe schemas (Pydantic, Zod, etc.). Never trust user input.
- **Error messages**: Never expose stack traces, internal paths, or DB errors to clients. Log them server-side; return a safe generic message.
- **Security headers**: CSP, X-Frame-Options, X-Content-Type-Options, Strict-Transport-Security, Referrer-Policy.

---

## 4. API Design

### REST Conventions
- Use nouns for resources (`/users`, `/orders`), verbs for actions only when no resource fits.
- HTTP methods as intended: GET (read), POST (create), PUT/PATCH (update), DELETE (remove).
- Correct status codes: 200, 201, 204, 400, 401, 403, 404, 409, 422, 429, 500, 502, 503.
- Idempotency: GET, PUT, DELETE must be idempotent. POST is not.

### Versioning
- Version in the URL (`/v1/`) or via headers. URL versioning is simpler and more explicit.
- Never break existing clients without a deprecation period and a migration path.

### Error Responses
Return structured errors: `{ "error": "code", "message": "human-readable", "request_id": "..." }`. Never return raw exceptions.

### Rate Limiting
Limit by user identity first, IP fallback second. Return `429` with `Retry-After`. Rate limit before hitting expensive resources (LLM calls, DB writes).

---

## 5. Database

### Schema Design
- Normalize to 3NF by default. Denormalize intentionally when read performance demands it.
- Every table needs a primary key. Prefer surrogate keys (auto-increment or UUID) unless natural keys are truly stable and unique.
- Foreign keys should cascade or restrict — never leave orphaned rows silently.

### Query Safety
- Parameterized queries always. Never string-interpolate user input into SQL.
- Index columns used in WHERE, JOIN, and ORDER BY. Profile before adding indexes blindly.
- Use transactions for multi-step writes. Roll back on failure.

### Migrations
- Schema changes go through migration scripts, never manual edits.
- Migrations must be reversible (or explicitly marked as irreversible with justification).
- Test migrations against a copy of production data before running.

### Connection Management
- Use connection pooling. Don't open a new connection per request.
- Set connection timeouts. A hung DB connection should not hang the app.
- In SQLite specifically: enable WAL mode; set `timeout` on connections; use `check_same_thread=False` carefully.

---

## 6. Cloud & Infrastructure

### 12-Factor App
1. Codebase: one repo, many deploys.
2. Dependencies: explicitly declared and isolated.
3. Config: in environment variables, not code.
4. Backing services: treat as attached resources (DB, queue, cache are all the same abstraction).
5. Build/release/run: strictly separated.
6. Processes: stateless and share-nothing. State in backing services.
7. Port binding: self-contained service exports via port.
8. Concurrency: scale out via process model.
9. Disposability: fast startup, graceful shutdown.
10. Dev/prod parity: keep environments as similar as possible.
11. Logs: treat as event streams (stdout); let the platform aggregate.
12. Admin processes: run as one-off processes in the same environment.

### Resilience Patterns
- **Retry with backoff**: Transient failures are normal in distributed systems. Retry with exponential backoff + jitter.
- **Circuit breaker**: Stop calling a failing service after N failures. Fail fast and let it recover.
- **Timeout**: Every external call must have a timeout. Hanging calls are worse than errors.
- **Bulkhead**: Isolate resources per service so one slow dependency can't exhaust the whole pool.
- **Health checks**: Liveness (am I running?) and readiness (am I ready to serve?) are separate concerns.

### IAM / Access Control
- Least privilege on every service account, role, and API key.
- No hardcoded credentials in code or config files.
- Rotate secrets regularly. Revoke immediately on suspected compromise.
- Audit access logs.

---

## 7. Testing

### Test Pyramid
- **Unit (many)**: Test pure functions and domain logic in isolation. Fast, no I/O.
- **Integration (some)**: Test that your code works with real dependencies (DB, external services). Hit a real test DB, not mocks.
- **End-to-end (few)**: Test the full stack through the public API. Slow; cover critical paths only.

### What to Test
- The happy path for every module (the thing it exists to do).
- Boundary values and edge cases that are load-bearing for correctness.
- Error handling at system boundaries (invalid input, external failures).
- Not: implementation internals, every permutation of valid input, behavior guaranteed by the language or framework.

### Test Principles
- Tests must be deterministic. Flaky tests erode trust.
- Each test should test one thing. Assertion bloat hides failures.
- Don't mock the database — integration tests should hit a real (test) DB to catch schema and query bugs.
- Tests are code. Apply the same quality standards: no duplication, clear names, no magic values.

---

## 8. Observability

### Logging
- Use structured (JSON) logging in production. Key fields: `timestamp`, `level`, `message`, `request_id`, `user_id`, `error`.
- Log at appropriate levels: `DEBUG` (dev only), `INFO` (operational events), `WARNING` (unexpected but recoverable), `ERROR` (needs attention).
- Log the what and why of failures, not just that they happened.
- Never log secrets, PII, or full request bodies in production.

### Metrics
- Instrument: request rate, error rate, latency (p50/p95/p99), queue depth, resource utilization.
- Alert on symptoms (high error rate, high latency), not just causes.

### Distributed Tracing
- Propagate a `request_id` (or trace ID) through every service and log entry.
- Correlate logs across service boundaries using this ID.

---

## 9. Code Quality

### Naming
Good names eliminate the need for comments. A function named `get_data()` is a failure; `fetch_user_by_email()` is not. Names should be accurate — if the function does more than the name says, rename or split.

### Function Design
- Functions should do one thing (SRP). If a function is longer than 30 lines, consider splitting.
- Prefer pure functions (no side effects, output depends only on input). Isolate side effects to the edges.
- Limit function parameters. More than 3–4 is a signal the function needs a data object or needs to be split.

### Comments
Only when the WHY is non-obvious: a hidden constraint, a subtle invariant, a known workaround. Code should document the what via naming; comments document the why. Delete stale comments — they're worse than none.

### Cyclomatic Complexity
Keep it low. Deep nesting is hard to reason about. Extract conditions into named variables or helper functions. Prefer early returns (guard clauses) over nested if-else trees.

---

## 10. Dependencies
- Pin versions in production (`==` not `>=`). Unpinned ranges cause silent breakage on redeploy.
- Audit regularly: `pip audit`, `npm audit`. Automate this in CI.
- Minimize dependencies: every dep is a security surface and a maintenance burden. Prefer stdlib where it's sufficient.
- Don't wrap standard libraries: write `datetime.now()`, not a custom `get_current_time()` that wraps it.

---

## 11. Concurrency & Async

### When to Use What
- **Async I/O (`async/await`)**: I/O-bound work — network calls, DB queries, file reads. A single thread handles thousands of concurrent operations by yielding while waiting. Don't use for CPU-bound work — it blocks the event loop.
- **Thread pool**: I/O-bound work that uses blocking libraries (can't be made async). Use `ThreadPoolExecutor`. The GIL (Python) limits CPU parallelism here.
- **Process pool**: CPU-bound work — image processing, data crunching, ML inference. Bypasses the GIL. Use `ProcessPoolExecutor` or `multiprocessing`. Higher overhead.
- **Message queue (Celery, RQ, etc.)**: Long-running or deferrable background work. Decouples task submission from execution.

### Thread Safety
- Shared mutable state across threads is the root of race conditions and deadlocks.
- Use locks (`threading.Lock`) to protect shared state — but minimize the locked region.
- Prefer message passing (queues) over shared memory wherever possible.
- Deadlock happens when two threads each hold a lock the other needs. Prevent by always acquiring locks in a consistent order, or using timeouts.
- Race condition happens when two operations interleave in ways that produce wrong results. Prevent by making operations atomic or serialized.

### Async Pitfalls
- Never `await` inside a CPU-bound loop — you'll starve other coroutines.
- Never call blocking I/O inside an async function without `run_in_executor`.
- `asyncio.gather()` for concurrent coroutines; `asyncio.create_task()` to fire and continue.
- Handle cancellation: tasks can be cancelled; always clean up resources in `finally` or `async with`.

### Immutability as a Default
Prefer immutable data structures. If state can't change, there's nothing to race over. In Python: tuples over lists, frozen dataclasses, avoid global mutable variables.

---

## 12. Performance

### The Cardinal Rule
Profile before you optimize. Premature optimization is the root of most avoidable complexity. Measure; find the actual bottleneck; fix it. `cProfile`, `py-spy`, browser DevTools, `EXPLAIN ANALYZE` in SQL.

### Common Bottlenecks
- **N+1 queries**: Fetching a list of records, then querying the DB once per record. Fix with JOIN or batch fetch. Always check your ORM's query log during development.
- **Missing indexes**: A full table scan on a large table when a WHERE/ORDER BY index would be trivial. Use `EXPLAIN`.
- **Unbounded queries**: No `LIMIT` on a query that could return millions of rows. Always paginate at the DB level.
- **Synchronous I/O in hot paths**: A blocking HTTP call inside a request handler serializes all requests. Make it async or move to a background job.

### Caching Strategy
- **In-process / memoization**: For expensive pure functions with repeated inputs. `functools.lru_cache`. Lives in RAM; lost on restart.
- **Distributed cache (Redis, Memcached)**: Shared across processes/instances. Use for session state, rate limit counters, computed results.
- **HTTP caching (`Cache-Control`, ETags)**: For read-heavy APIs. Let clients and CDNs reuse responses.
- **CDN**: For static assets and geographically distributed reads.
- Cache invalidation is the hard part. Prefer short TTLs + cache-aside over complex invalidation logic.

### Data Volume
- Stream large datasets; don't load them all into memory. Generators in Python, streaming responses in HTTP.
- Compress payloads (gzip/brotli) for large API responses.
- Paginate with cursor-based pagination (not offset) for large, frequently-updated datasets — offsets become stale and expensive.

---

## 13. Error Handling

### Fail Fast
Detect invalid state as early as possible. Validate inputs at the boundary. Raise immediately rather than letting bad data propagate deeper where the root cause becomes obscured.

### Don't Swallow Exceptions
```python
# Bad — the error disappears
try:
    do_thing()
except Exception:
    pass

# Good — at minimum, log it
except Exception as e:
    logger.error("do_thing failed", exc_info=True)
    raise
```
Silent failures are the hardest bugs to diagnose in production.

### Structured Error Types
Define specific exception classes for specific failure modes. `DatabaseConnectionError` is more useful than `RuntimeError("db failed")`. Callers can catch what they can handle and let everything else propagate.

### Retry vs Propagate
- **Retry**: transient failures (network timeout, 503, rate limit 429). Use exponential backoff with jitter. Cap retries (3–5 max).
- **Propagate**: logic errors, bad input, auth failures — these won't succeed on retry.
- **Dead letter queue**: For background jobs, failed tasks that exhaust retries go to a DLQ for inspection, not silent discard.

### Graceful Degradation vs Fail Fast
- **Fail fast**: preferred for data integrity. If you can't write correctly, don't write at all.
- **Graceful degradation**: preferred for user-facing features. If a non-critical component fails (recommendations, analytics), serve the core experience without it. Flag the degradation in logs and metrics.

### Error Context
When catching and re-raising, preserve the chain: `raise NewError("context") from original_error`. The original traceback stays attached.

---

## 14. Git & Version Control

### Commit Hygiene
- **Atomic commits**: one logical change per commit. If the commit message needs "and", it's probably two commits.
- **Conventional Commits format**: `type(scope): short description` — e.g., `feat(auth): add refresh token rotation`, `fix(db): handle null email on login`. Types: `feat`, `fix`, `refactor`, `test`, `docs`, `chore`, `perf`.
- Write the commit message for the person who will read `git blame` in 18 months. Describe the why, not the what.
- Never commit secrets, credentials, or `.env` files. If you do, rotate the credentials immediately — git history is permanent.

### Branching Strategy
- **Trunk-based development**: everyone commits to `main` frequently (at least daily), behind feature flags if needed. Preferred for fast-moving teams. Reduces merge hell.
- **Gitflow**: long-lived `develop`, `release`, `hotfix` branches. More process overhead. Better for infrequent, versioned releases.
- Short-lived feature branches (hours to days) are healthier than long-lived ones (weeks). The longer a branch lives, the worse the merge.

### PR Hygiene
- PRs should be small and reviewable in under 20 minutes. If yours takes longer, split it.
- One concern per PR. A refactor PR and a feature PR should not be the same PR.
- Never force-push to `main` or shared branches. Rewrite history only on your own unreviewed branch.
- Resolve review comments, don't just dismiss them.

---

## 15. CI/CD

### Core Principles
- No manual deployments to production. If you can deploy by hand, someone will, and it won't match what CI would have done.
- CI is the gatekeeper. Tests, linting, and security scans run on every PR. Merging a PR that failed CI is a team-level decision, not an individual one.
- Deployment pipeline: build → test → staging deploy → smoke test → production deploy. Each stage is a gate.

### Deployment Strategies
- **Blue/green**: two identical environments; traffic switches atomically. Instant rollback by switching back.
- **Canary**: route a small % of traffic to the new version. Watch metrics. Ramp up or roll back.
- **Feature flags**: decouple deployment (code goes to production) from release (feature is turned on). Lets you dark-launch, A/B test, and kill switches at runtime.

### Rollback
Every deploy must be reversible. Know your rollback procedure before you deploy. Automate it if possible. A rollback that takes hours is not a rollback strategy.

### Environment Parity
Dev, staging, and production should use the same OS, runtime versions, and service configurations. "Works on my machine" is an environment parity failure.

---

## 16. Semantic Versioning & Compatibility

### SemVer: MAJOR.MINOR.PATCH
- **PATCH (1.0.1)**: backwards-compatible bug fix.
- **MINOR (1.1.0)**: backwards-compatible new feature.
- **MAJOR (2.0.0)**: breaking change.

### Rules
- Never silently break a contract. If you remove or change a public API, bump MAJOR and give a deprecation period.
- Deprecation lifecycle: mark `@deprecated` → warn in logs → remove in next major version. At minimum one version warning.
- Internal APIs (not public, not in a library) don't need SemVer, but breaking them still requires coordination.
- Pin your dependencies to a version range you've tested. `^1.2.0` is reasonable for libraries; `==1.2.0` for production deployments.

---

## 17. Functional Programming

### Core Ideas
- **Pure functions**: output depends only on input, no side effects. Easy to test, easy to reason about, safe to parallelize.
- **Immutability**: don't mutate data in place — return new values. Eliminates an entire class of bugs.
- **Side effects at the edges**: the core of your application should be pure functions transforming data. I/O, DB calls, and API calls live at the entry/exit points, not buried inside business logic.
- **Referential transparency**: you can replace a function call with its return value and the program behaves identically. This is the consequence of purity.

### Practical Patterns
- Prefer `map`, `filter`, `reduce` over mutating loops when the intent is transformation.
- Use generators for lazy evaluation of large sequences — they don't build the full collection in memory.
- Avoid global mutable state. Pass state explicitly.
- Higher-order functions (functions that take or return functions) are powerful for composition without subclassing.

### When Not to Go Full FP
Pure FP everywhere in Python is unidiomatic and often slower. Use these principles selectively: keep business logic pure, accept that I/O layers will have side effects, and don't force monadic patterns where a simple `if` works.

---

## 18. AI & LLM Integration

### Context Engineering
The quality of LLM output is almost entirely determined by the quality of context provided. Treat prompt construction with the same care as code.

- Include only what's necessary. Every unnecessary token costs money and dilutes signal.
- Stable system prompts + variable user content. The system prompt is the "policy"; the user turn is the "data." Keep them clearly separated.
- Structure matters. XML tags, headers, and clear delimiters help the model parse complex prompts.
- Be explicit about output format. If you need JSON, say so and give a schema or example.
- Chain of thought for complex reasoning. Ask the model to think step by step before answering.
- Few-shot examples. 2–3 input/output examples in the prompt outperform long instructions for format compliance and style matching.

### Cost Optimization
- **Prompt caching (Anthropic)**: Structure prompts so the large, stable portion (system prompt, long documents) comes first and is reused across calls. Cache hits cost ~10% of normal input tokens.
- **Model selection**: Use the cheapest model that reliably meets quality requirements. Route by task type.
- **Batching**: Use the Batch API for non-real-time workloads. ~50% cost reduction.
- **Output length control**: Set `max_tokens` tightly. Verbose responses cost more and are often lower quality.
- **Cache at the application layer**: If the same prompt is likely to be called repeatedly, cache the LLM response with a TTL.

### Token Management
- Know your model's context window. Don't silently truncate.
- Count tokens before sending, not after.
- For long documents: chunk and summarize, use retrieval (RAG) to fetch only relevant sections.
- Track token usage per call and per user. Log `input_tokens`, `output_tokens`, and `cache_read_tokens`.
- Implement per-user quotas before going to production. An uncapped LLM endpoint will be abused.

### Quality & Evaluation
- Evals are the unit tests of AI features. Before shipping an AI feature, define a small eval set (20–50 examples) with expected outputs and a scoring rubric.
- Golden dataset: Curate a set of real inputs with known-good outputs. Run every prompt change against it.
- Metrics by task type: Classification → precision/recall/F1. Extraction → exact match or ROUGE. Generation → human eval or LLM-as-judge.
- A/B test prompt changes on a sample of real traffic before full rollout.
- Monitor output quality in production: log a sample of inputs/outputs, review them, watch for drift.

### Reliability Patterns
- **Structured output / tool use**: For any LLM call that produces data your code will parse, use JSON mode or tool/function calling. Never parse freeform text if you can avoid it.
- **Retry with backoff on 429 and 529**: Retry with exponential backoff + jitter. Cap at 3–5 attempts.
- **Timeout every call**: A hung LLM call should not hang your server. Set a timeout (30–60s is typical); fail gracefully.
- **Streaming for UX**: For user-facing generation, stream the response.
- **Pin model versions**: Use `claude-sonnet-4-6` not `claude-sonnet-latest`. Model updates can change behavior.
- **Fallback strategy**: If the primary model fails, degrade gracefully — return a cached result, a simpler heuristic answer, or a clear "service unavailable" message.

### Security for AI Features
- **Prompt injection**: User-supplied text that ends up in your prompt can hijack instructions. Sanitize, delimit (`<user_input>` tags), and validate outputs.
- **Never trust LLM output as safe**: Treat LLM output like user input — sanitize before rendering in HTML, validate before using as a DB value, never exec or eval it.
- **Don't leak system prompts**: Sensitive instructions can be extracted with enough prompting. Don't put secrets or internal logic in prompts.

---

## 19. External API Client Patterns

### Every External Call Needs
- **Timeout**: Set connection timeout and read timeout separately.
- **Retry with backoff**: Transient failures should be retried. Use exponential backoff with jitter. Don't retry 4xx errors (except 429).
- **Circuit breaker**: After N consecutive failures, stop calling the service for a cooldown period.
- **Error handling**: Parse error responses. A 400 from an API means something different from a 500.

### Client Architecture
- **Singleton clients**: Initialize HTTP clients and SDK clients once at startup, not per-request.
- Prefer official SDKs over raw HTTP when they exist.
- Centralize external calls: all calls to a given service in one module. Makes it easy to mock, swap, or add observability.

### Auth & Rate Limits
- Store API keys in environment variables, never in code.
- Respect `Retry-After` headers on 429 responses.
- Use idempotency keys for write operations (payment APIs). If you retry a charge without one, you'll double-charge.

### Webhooks
- Validate webhook signatures (HMAC-SHA256) before processing. Never trust an inbound webhook payload without verifying the signature.
- Return `200` immediately, then process async. Webhook delivery has timeouts; slow processing causes retries and duplicate events.
- Make webhook handlers idempotent — you will receive the same event more than once.

---

## How to Apply This Skill

When evaluating a question or code:

1. Identify which domain(s) are relevant.
2. Apply the standards from those sections — cite the principle by name.
3. Give specific, actionable feedback: "This violates SRP because..." or "The industry-standard pattern here is Repository because..."
4. If multiple approaches are valid, state the tradeoff clearly and recommend the one that fits the project's constraints.
5. If the code is already correct, say so. Don't manufacture issues.
