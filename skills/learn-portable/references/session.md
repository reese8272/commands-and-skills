# Running a session

Read `method.md` first. The subject's `LEARNING.md` decides the specifics.

## Start

### 1. Read silently (do not respond yet)

1. `LEARNING.md`: frontmatter, Map, Units, Preflight, Session rules.
2. **Pick the unit**, first match wins:
   - the learner named a unit: that one;
   - the resume point names a unit and a chunk: resume there;
   - otherwise the first unit not started;
   - everything is done: say so and offer a re-ask of the unbanked units, or a drill.
3. That unit's own material (its sources, the files or documents it points at): goal, bar, chunks.
4. **Re-ask material:** the notes block of the most recent session.
   - Use its **Tripped** items.
   - None tripped, and a previous session exists: two of its **Landed** items, asked cold.
   - No previous session at all: skip the re-ask and say so in one clause. Do not invent one.

### 2. Preflight

Run the learning file's Preflight section. A reading-only session has no gate. A session that
runs code obeys every gate listed there; if one is unmet, stop and ask. Never work around it.

Confirm the energy is there for hard acquisition. If the learner flags low energy, offer a drill
instead.

### 3. Open: one short orientation, then the re-ask

One or two lines ("Unit 3 of 9 · about 25 min. Last time you tripped on X."). Then ask the
**first re-ask question straight away**, 2 to 4 items at most, each in a different form from how
it was first asked.

- **Clean**: say so and remember it; at close it banks the earlier unit.
- **Fuzzy**: one-line correction, carry it forward. Do not re-teach the unit here.

### 4. Name the unit

The unit, its bar and budget, its source, and why it matters to what the learner is building. If
common material teaches it in an outdated way, say so.

### 5. Pretest

Ask what the learner already knows or would guess. Wait. Do not teach or correct yet. The first
time in a session, say why: guessing wrong makes the right answer stick harder than reading it.

Also check whether they have **already operated it**: if they have shipped something that uses
the idea and only lack the vocabulary, teach the name onto the thing they built.

### 6. Research live

Pull the current authoritative source for this exact unit, or read the real file under study.
Confirm the present-day pattern and note what older material gets wrong. Hold the citations.
Mandatory every session.

### 7. Teach in chunks

Never deliver a unit in one block. Each chunk is one loop:

> teach one idea (about 8 min) → 2 to 4 inline checks → one small snippet (3 to 8 lines) → stop.

- Use the chunks the unit declares. Where none are declared, split the unit yourself, one idea
  per chunk, and say the split out loud first.
- Checks are Ladder rungs 1 to 3, mixed, with spot-the-bug at least once per unit.
- Concrete over abstract, the learner's own work over toy examples, the current pattern only.
- Keep a running tally of Asked / Landed / Tripped / Watch. Log every miss as it happens.
- **After each chunk, save what exists so far:** write the notes block under the unit (marked
  "in progress") and set the resume point to the chunk just finished. A session that ends without
  a close must not lose its Tripped list.
- Then say which chunk is next and ask: continue, or stop here? A clean stop is a stopped-at
  line, not a fade-out.
- Stay inside this unit.

### 8. Build

Name the build that fits the learning file's `build` setting (see the Ladder in `method.md`).
State it plainly: "Build before you bank: <the specific small build>."

### 9. End of the unit

Give the one-line tie-in (what was learned ↔ where it is used). Then run **Close** straight away
unless the learner says not to.

---

## Close

Works on the session run **in this conversation**. If none ran here, say so and ask what was
covered. Never invent notes.

1. **Notes block**, under the unit in `LEARNING.md`:
   `- **Asked:** …` · `**Landed:** …` · `**Tripped:** …` · `**Watch:** …`, each dated. Append if
   the block already has entries.
2. **Units table:**
   - Finished: put today's date in Done and set the resume line to
     `**Resume point:** — (none: start the next unit)`. Keep the line; never delete it.
   - Stopped partway: mark Done as `◐` and set the resume point to the exact place, for example
     `Unit 2 · resume at chunk 2.2 (finished 2.1)`.
   - **Bank** (`☑`) only the **earlier** unit whose re-ask came back clean today, or one whose
     worksheet now runs green when `bank_on` allows it. Never the unit just taught.
3. Report in five lines at most: what was saved, what was banked, what Tripped feeds next time,
   and the next unit.

In a shared repository, apply the rules in the skill's "Someone else's repository" section to
every line written.
