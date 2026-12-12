---
description: A short retrospective with the developer on the two or three decisions that taught the most in the change just finished.
---

A change was just finished. Now we learn from it.

Review what was built in this conversation (in a git repository, the branch's diff against the
repository's default branch; otherwise the files that were changed) and run a structured retrospective with
the developer. This needs the developer present, so it cannot run in a subagent. Stop after the two
or three decisions, or when they say that is enough.

## Process

**Step 1 — Read the implementation**
Review what was built. Identify 2-3 decisions worth examining — good or bad.

**Step 2 — Ask targeted questions**
One at a time. Focus on *reasoning*, not just *what was done*.

Good questions:
- "Why did you use X here instead of Y?"
- "What would happen if this received [edge case input]?"
- "If you rewrote this tomorrow, what would you do differently?"
- "Where is the part you're least confident in?"
- "What did you learn mid-implementation that changed your approach?"

**Step 3 — Give honest feedback on the implementation**
After the conversation, give a short structured review:

**What worked well** — Specific things done right and why they matter.
**What could be stronger** — Specific improvements, with a brief explanation of the tradeoff.
**One thing to remember** — A single takeaway that applies beyond this specific feature.

## Rules
- Ask questions before giving feedback. Understand the reasoning first.
- Do not turn this into a full code review. Focus on learning, not completeness.
- Be direct. "This works but it's fragile because X" is more useful than "nice job overall."
- If the code is genuinely solid, say so specifically. Empty praise is useless, but earned praise builds calibration.
