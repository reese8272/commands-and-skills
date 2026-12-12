---
name: update-notes
description: >-
  Condense the current study conversation about a paper/document into the user's Master
  Notes file as a compact, look-up-friendly section. Invoke when the user runs /update-notes,
  or says "update my notes", "add this to the master notes", "save what we covered".
  Combines three sources: the paper itself, the notes the user already wrote, and what was
  discussed (key ideas, things they struggled with, quiz questions, connections).
---

# /update-notes — turn a study session into a quick-reference section

The output is a **look-up guide**, not a transcript. The user should be able to open it
weeks later and in 60 seconds recall what the paper said, what tripped them up, and what
they figured out on their own.

## 1. Gather the three sources

1. **The paper.** Identify which document the conversation was about (ask only if truly
   ambiguous). Re-read it — `.docx` via `pandoc "<file>" -t plain`; PDFs via the pdf skill.
2. **The user's existing notes.** Find the notes file in the working directory (default:
   `Master Notes and Questions.md`; if none exists, create it). Read it fully.
3. **The conversation.** Scan this session for: definitions given, corrections/refinements
   made to the user's understanding, questions asked (by either side) and their answers,
   follow-up questions the user raised, and anything left open.

## 2. Write (or update) one section per paper

Use this structure. Keep every bullet to one line where possible. Cut anything the user
already clearly knew and nothing in the conversation reinforced.

```markdown
## <Paper title>
*Last updated: YYYY-MM-DD*

**In one line:** <the core definition/thesis, in plain words>

### 📝 My own notes
<The user's pre-existing notes for this paper, preserved in their words. Light cleanup of
typos only. These are their independent connections — never drop or reword them.>

### 🔑 Key ideas
<The paper's essentials, condensed. Prefer a small table when the paper has a list/framework.>

### ⚠️ Watch out / clarified
<Concepts the user got partially wrong, missed, or asked follow-ups about — each as
"Misconception → correction" or "Q → short answer". This is the most valuable section.>

### 🔗 Connections
<Links to other papers/sections in the notes, real-world examples, or the user's own
analogies. Omit the heading if there are none yet.>

### ❓ Self-check
<The quiz questions from the session, each with a one-line answer. Mark the ones the user
struggled with (⚠️).>

### 🔜 Open questions
<Anything unresolved or worth verifying later. Omit if none.>
```

## 3. Rules

- **Never delete the user's own words.** Their notes move into "My own notes" verbatim
  (fix obvious typos only). If they wrote notes outside any section, keep them.
- **Update, don't duplicate.** If a section for the paper exists, merge new material into it
  and bump the date; don't append a second copy.
- **Compact beats complete.** Target roughly one screen per paper. If a bullet needs two
  lines, it's probably two ideas or too much detail.
- **Plain language.** Write the way the user would explain it to a coworker, not the paper's
  jargon — keep jargon only when it's a term they need to recognize (bold it once).
- Keep an index at the top of the file listing each paper section, so it scales as more
  papers are added.
- After writing, tell the user in 2–3 lines what was added/changed. Don't paste the notes back.
