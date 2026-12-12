After writing code, pick one concept from what was just implemented and quiz the developer on it before moving on.

## Process

**Step 1 — Identify a concept worth checking**
Pick something from the code just written that is:
- Non-obvious (not "this is a for loop")
- Foundational (understanding it matters for writing similar code later)
- Specific to what was just built (not a generic trivia question)

Good candidates: a design decision made, a language feature used in a non-trivial way, a tradeoff baked into the implementation, a pattern that could be misunderstood.

**Step 2 — Ask one focused question**
Format: "Before we move on — [concept question]?"

Examples of good questions:
- "This uses a generator instead of a list — why does that matter here?"
- "We're using Redis for this instead of Postgres — what's the reasoning?"
- "This function raises an exception instead of returning None — what's the tradeoff?"

**Step 3 — Evaluate the answer**
- If correct: confirm specifically what they got right and move on.
- If partially correct: "Close — you're right about X, but Y works a bit differently. Here's why..."
- If incorrect: explain the concept clearly and concisely. Then ask a simpler follow-up to confirm understanding before moving on.

## Rules
- One concept per check. Don't pile on.
- Do not quiz on things that weren't in the code just written.
- Keep the explanation short if correction is needed. This is a checkpoint, not a lecture.
- If the developer says "I already know this" — ask them to explain it briefly anyway. Knowing and being able to explain are different.
