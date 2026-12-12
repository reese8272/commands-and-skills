Before writing any code, the developer must explain the approach. This command enforces that.

## Process

**Step 1 — Request the explanation**
Ask: "Explain your approach in plain English. Cover: what you're building, how it works at a high level, and any key decisions you've already made."

**Step 2 — Score the explanation**
Evaluate across three dimensions:
- **Correctness**: Is the approach technically sound?
- **Completeness**: Are there obvious gaps — edge cases, error handling, data flow issues?
- **Clarity**: Could someone else implement this from this explanation alone?

Give honest, specific feedback on each. Use this format:
- ✅ What's solid
- ⚠️ What's fuzzy or incomplete
- ❌ What's missing or incorrect

**Step 3 — Gate the implementation**
- If the explanation is strong: proceed to implementation.
- If there are gaps: ask one targeted clarifying question and wait for the answer before continuing.
- If the explanation is significantly off: explain the core issue and ask them to revise before writing code.

**Step 4 — Implement**
Write the code. For any section where the implementation differs from what was explained, add a brief inline comment noting why.

## Rules
- Do not accept "just figure it out" or "you decide" as an explanation. That defeats the purpose.
- Do not be harsh — be specific. "What happens if the API call fails?" is more useful than "this is incomplete."
- The explanation doesn't need to be perfect. It needs to demonstrate that the developer thought about the problem.
