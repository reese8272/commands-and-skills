# Building a learning file

Used when there is no `LEARNING.md`. The output is a learning path that rests on what several
independent sources agree on, plus the edge cases worth the time, with every claim traceable.

Start from `assets/LEARNING.template.md`, next to this skill's `SKILL.md`.

## 1. Scope (one batched question)

- Why now: what triggered this?
- What must the learner be able to do at the end? This sets the bar of the core units.
- Is there a deadline?
- What do they already operate without having the vocabulary for it?
- Where should the file live? In a repository shared with other people, follow the skill's
  "Someone else's repository" section before writing anything.

## 2. Local first

If the subject is a codebase or a set of documents in this folder, read it before the web:

1. **Map**: a one-page picture of the parts.
2. **Trace**: one real action followed end to end.
3. **Zoom**: the four to six files or sections that carry the weight.

Local facts are primary sources.

## 3. Sources

At least **three independent sources of at least two kinds, one of them primary**. Five for a
subject whose core units are `[A]`.

| Kind | What counts |
|---|---|
| **P** primary | the specification, the official documentation, the source code, the original paper |
| **S** syllabus | a recognised course outline, a standard textbook's contents, an official learning path |
| **X** practitioner | engineering write-ups, post-mortems, lists of common failures |

- Two articles that paraphrase the same documentation count as one source.
- Every source is fetched and read in this session. None is cited from memory.
- Record the version or date of each source; subjects move.

## 4. Coverage matrix

List every topic the sources raise, and mark which sources cover it. Then sort:

- **Common ground**: covered by at least two independent sources, one of them P or S. These
  become the core units.
- **Edge case, kept**: covered by one source, and at least one of these is true: it is a failure
  mode with a concrete cost; the stated goal needs it; a primary source flags it as a common
  mistake or a deprecation.
- **Left out**: everything else, each with a one-line reason.
- **Sources disagree**: record both positions and the resolution (the primary source wins; the
  newer one wins on questions of currency). These make the best spot-the-bug material.

## 5. Sequence

- Prerequisites first.
- One sitting per unit, sized to its bar's budget (`method.md`, Depth bars).
- A bar on every unit; a **Breaks if wrong:** line on every `[A]`.
- Tie each unit to something in the learner's own work where one exists.

## 6. Write

1. Write `LEARNING.md` at the agreed place.
   - Citations go in `## Sources` as `[S1]`, `[S2]`, each with URL or path, publisher, kind, date
     accessed and version. Every unit row carries its source ids.
   - The matrix outcome goes in `## How this map was built`: counts, the kept edge cases with the
     reason each was kept, what was left out, and the disagreements.
2. Show the unit list and ask whether to start unit 1 now.

## The file's frontmatter

Plain `key: value` lines between two `---` lines.

| Key | Values | Meaning |
|---|---|---|
| `subject` | text | what is being learned, in one line |
| `status` | `active`, `paused`, `done` | |
| `created` | `YYYY-MM-DD` | |
| `bank_on` | `reask` or `reask-or-build` | what banks a unit |
| `build` | `hands-on`, `worksheet`, `none` | what Ladder rungs 4 and 5 are here |

## Adding a unit (`new <topic>` when a file exists)

1. Confirm the topic back and set its bar by how deep the work needs it: `[A]` if the learner must
   produce it cold, `[B]` if decision level is enough, `[C]` if they only need not to be
   blindsided.
2. Research it per steps 3 and 4, scaled down: two independent sources, one primary, is enough
   for a single unit.
3. Add the row to the Units table and its notes block below, then run it as a normal session.
