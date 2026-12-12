---
description: "Review the codebase for architectural problems that compound over time: coupling, cohesion, boundaries. Reports only."
argument-hint: "[scope]"
context: fork
agent: general-purpose
model: opus
effort: high
background: false
---

Review the current codebase for architectural problems. Focus on issues that will compound over time — not style preferences.

## What to Look For

**Coupling**
- Business logic leaking into API route handlers or UI layers
- Functions or classes that know too much about each other
- Hardcoded dependencies that should be injected

**Cohesion**
- Modules that do too many unrelated things
- Related logic scattered across multiple files with no clear home

**Boundaries**
- Unclear ownership between layers (e.g., who owns validation? who owns error formatting?)
- Direct database calls from places that shouldn't know about the database

**For pipeline / state-machine / graph-based code (LangGraph, workflows, ETL, etc.)**
- State/data schemas that are bloated or poorly typed
- Stages/nodes doing too much (mixing fetch, transformation, and formatting in one place)
- Missing checkpoint/resume points where state loss would hurt

**For request/response services (any web framework)**
- Route/request handlers doing work that belongs in a service layer
- Missing dependency injection patterns
- Inconsistent error handling across endpoints

## Output Format

**Findings** — List each issue with:
- Location (file + function/class if applicable)
- Problem (one sentence, specific)
- Risk (what goes wrong as the codebase grows)

**Recommended Actions** — Prioritized list. Label each as:
- `Now` — fix before adding more features
- `Soon` — address in the next refactor pass
- `Later` — worth tracking, low urgency

## Rules
- Do not rewrite code during this phase. Identify and explain only.
- If the codebase is too small to have architectural problems yet, say so explicitly and note what patterns to watch for as it grows.

Scope, when one was given: $ARGUMENTS
