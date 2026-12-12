---
description: Verify that documentation matches the current code and flag what is missing, outdated or misleading. Reports only; changes nothing.
argument-hint: "[scope]"
context: fork
agent: general-purpose
model: opus
effort: high
background: false
---

Verify that all documentation accurately reflects the current code. Flag anything that's missing, outdated, or misleading.

## What to Check

**Docstrings**
- Does every public function and class have a docstring?
- Does the docstring accurately describe what the function currently does (not what it used to do)?
- Are parameters and return types documented? Do they match the actual signature?
- Are exceptions documented if they're raised intentionally?

**Inline comments**
- Do comments explain *why*, not just *what*?
- Are there any comments that describe old behavior and no longer apply?
- Is there commented-out code that should be removed?

**README**
- Does the setup/installation section still work?
- Are all environment variables documented?
- Does the usage section reflect the current API or CLI interface?
- Are there features or endpoints that exist but aren't mentioned?

**Type annotations** (in languages that support them)
- Are type annotations present on public functions/signatures?
- Do the annotations match the actual types being passed and returned?

## Output Format

For each issue found:
- **Location**: file + function/section
- **Issue**: what's wrong or missing (one sentence)
- **Fix**: what it should say or include

At the end, give an overall doc health rating:
- 🟢 Good — minor gaps only
- 🟡 Needs work — multiple outdated or missing sections
- 🔴 Significant gaps — documentation cannot be trusted

## Rules
- Do not rewrite docs during this phase. Flag and describe only.
- If docs are accurate and complete, say so. Don't manufacture issues.
- Prioritize: outdated info is worse than missing info. Misleading docs are the highest risk.

Scope, when one was given: $ARGUMENTS
