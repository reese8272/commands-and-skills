---
description: Compress a sprawling explanation, project state, or conversation into a short structured brief without losing anything load-bearing
---

Translate what follows into something a human can hold in their head. This is a translation task, not a summarization task. The audience is Reese reading — not an agent reasoning.

Summarizing shortens everything evenly and drops important things alongside filler. Do not do that. Apply the filter below instead.

Scope: $ARGUMENTS

- No argument — brief the current conversation and what we are working on right now.
- A topic, question, or project area — brief that.
- Pasted text or a file path — brief that content.

## The filter

Apply one test to every candidate fact: **does this change what Reese knows or does?**

If yes, it survives regardless of length cost. If it exists only to justify how a conclusion was reached, it goes.

**Cut:**
- File paths, line numbers, function and variable names (keep the one path he has to open or approve)
- Command output, tool output, logs, stack traces
- Alternatives that were considered and rejected
- The reasoning chain that led to a conclusion — report the conclusion
- Verification steps (keep how sure in a few words: tested end to end, tested against a mock, or not tested)
- Restatements of the question, preamble, hedging, throat-clearing

**Never cut** — these survive regardless of the word budget:
- A decision Reese owes someone, or that someone is waiting on
- A blocker
- Anything risking data loss, security exposure, or money
- Anything with a deadline, or an external party waiting
- Anything that contradicts what he was previously told

## Output format

Use this skeleton exactly, in this order:

```
**Bottom line:** <one sentence — the single most important thing>

**Where things stand**
- <3-5 bullets, facts only, no justification>

**What's in the way**
- <blockers and risks>

**Your call**
- <each decision only Reese can make, as a question, then the option you recommend and why in one clause>
```

Omit `What's in the way` entirely if genuinely nothing is blocked. Omit `Your call` entirely if there is genuinely no decision pending. Never pad either section to fill the shape.

If anything from the never-cut list got compressed away, append one line:

`Left out: <thing> — ask if it matters.`

## Language rules

- Plain language. Say the thing directly.
- No jargon unless it is load-bearing. When it is, define it inline in about three words on first use.
- Simpler language is not condescension. Do not explain what he clearly already knows, and do not narrate basics to fill space.
- Numbers over adjectives — "277 records" beats "a number of records".

## Rules

- **About 200 words for the brief body.** A ceiling for everything except the never-cut items: when
  those alone need more, go over, and say in one line that you did. Under is fine.
- **Never invent certainty the underlying material does not have.** If something is unknown, say "unknown" rather than smoothing it into a confident sentence. A confident wrong brief is worse than a long right one.
- No preamble, no "here's your brief", no closing offer of more detail. Start at `**Bottom line:**`.
- **One-shot.** After producing the brief, return to normal working detail on the next message. Do not stay in brief mode.
- Must work in any repo and with no repo — this is a global personal command.
- Never write a secret value. Reference credentials, keys, tokens, and hosts by name only.

## Starting

If there is genuinely nothing to brief — empty conversation, no argument, nothing in scope — say so in one line and ask what to brief. Do not fabricate a status report.
