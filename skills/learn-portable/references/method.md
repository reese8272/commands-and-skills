# The method

One method for every subject. A subject's `LEARNING.md` adjusts it (what banks a unit, what the
build step is); it does not replace it.

## The seven rules

1. **Guess before you are taught**, out loud, even when sure of being wrong (the pretesting
   effect).
2. **One idea, then a check.** Teach about 8 minutes, then 2 to 4 checks, then a 3 to 8 line
   snippet, then stop.
3. **Vary the form.** Fill-in, short answer, spot-the-bug, mixed. Never the same form twice in a
   row.
4. **Write down what went wrong, in the moment, with the correction.** That is the `Tripped` list.
5. **Build something with it before calling it learned.** Five minutes counts.
6. **Do not mark it done in the session that taught it.**
7. **Re-ask it after a real gap**, mixed in with other topics.

Worst-day minimum: recall one thing, cold, out loud, without looking. Three minutes is a rep.

## Depth bars

The bar is the rationing decision, and it binds in both directions.

| Bar | Means | Done sounds like | Budget |
|---|---|---|---|
| **`[A]` build it** | implement it cold; name the failure mode | "I can write it, say why this over that, and what breaks if I'm wrong." | ~30 min |
| **`[B]` explain it** | defend the decision, not the internals | "I know when to reach for it and the one-line why." | ~15 min |
| **`[C]` name it** | one sentence, enough not to be blindsided | "I know what that is and where it shows up." | ~5 min |

- `[A]`: mechanism, why this over that, and the failure mode. Every `[A]` unit carries a
  **Breaks if wrong:** line, and that line is earned in the session: the learner produces the
  failure mode before it is confirmed.
- `[B]`: the decision only. Do not go into internals.
- `[C]`: one or two sentences, then move on. If it needs more, say so and let the learner promote
  it.

## The Ladder

A unit is a climb from cued recall to unassisted production, with support removed one rung at a
time.

| Rung | Form | Where |
|---|---|---|
| 1 | Fill-in-the-blank (lists and orderings that must be automatic) | in session, per chunk |
| 2 | Short answer, 1 to 3 sentences, cold (the default) | in session, per chunk |
| 3 | Spot-the-bug: 3 to 8 lines, exactly one real defect, taken from the subject's real failure modes | in session, at least once per unit |
| 4 | Completion problem: scaffolding pre-filled, intent-only TODOs | after the session |
| 5 | The project: production with no scaffolding | after the session |

- Every question uses the same mould: **why this over that · when it matters · what breaks if you
  get it wrong.**
- Rungs 1 to 3 mix. Scaffolding is removed, never re-added.
- Rungs 4 and 5 depend on the learning file's `build` setting:
  - `hands-on`: change one thing in running code and watch one test react.
  - `worksheet`: one runnable worksheet per section, with concept questions, exercises whose TODOs
    state intent and shape (never the line that makes the test pass), pre-written tests, and an
    answer key at the very bottom.
  - `none`: a real use of the idea (a message, a design note, an explanation to someone).

## Banking

A teaching session may mark a unit started (`◐`). It never marks it banked.

What banks a unit is the learning file's `bank_on`:

- `reask`: a clean cold re-ask in a **later** session.
- `reask-or-build`: a clean later re-ask, **or** the worksheet running green.

Not negotiable by enthusiasm. A confident explanation thirty seconds after teaching is the least
reliable moment to judge.

## The notes block

Written during the session, not reconstructed after. Four fixed headings, terse and specific:

- **Asked**: questions the learner raised unprompted. These map the real edge of their model.
- **Landed**: what they restated correctly and cold. Safe to build on.
- **Tripped**: what was wrong or fuzzy, **with the corrected version in one line.** This is the
  next session's re-ask and the drill queue.
- **Watch**: recurring patterns across sessions (a habit of reasoning, a vocabulary gap).

A partial block beats a missing one; mark it "in progress".

## Grading

- **Correct**: confirm and move.
- **Partial**: name the exact missing piece in one sentence; let the learner take another swing.
- **Wrong**: correct it at once, then re-ask a narrower version before continuing.

Three things to watch for in any learner:

- **The rule instead of the reason.** Asked "why", the first sentence may restate the rule. Grade
  the second sentence. The why of a decision is what it costs when it is wrong.
- **Already operated it.** They may have shipped the thing and only lack its name. Check before
  teaching from zero.
- **Confident immediately after.** An explanation given right after teaching sounds right and is
  the least reliable signal. Bank later.
