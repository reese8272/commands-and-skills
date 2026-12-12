---
name: log-issue
description: >-
  Record a real, diagnosed problem (and how it was ACTUALLY solved) to the central
  cross-project issues log at ~/.claude/ISSUES_LOG.md, so the same problem is never
  re-investigated or re-fixed from scratch. Invoke when the user runs /log-issue, says
  "log this issue / save this problem / so we don't forget this", or right after a
  non-trivial bug/outage has been root-caused. Also use it as a LOOKUP: before debugging
  a hard failure, check whether the symptom is already in the log.
last_verified: 2026-06-22
---

# /log-issue — durable cross-project problem log

The log lives at **`~/.claude/ISSUES_LOG.md`** (user scope — shared across every project).
Its job: capture the *true* root cause and fix of real problems so future sessions look it up
instead of rediscovering it. It is most valuable for problems whose obvious hypothesis was
**wrong** — record what was ruled out so we don't chase it again.

## Two modes

### A. LOOKUP (do this FIRST when facing a hard failure)
Before diagnosing any non-trivial failure, search the log:
- `grep -i -F "<error string or keyword>" ~/.claude/ISSUES_LOG.md` (search the `Signature:` lines;
  `-F` because an error string is full of characters a pattern would misread).
- If there's a match, start from the recorded root cause / ruled-out hypotheses. Tell the user
  "we've hit this before — see ISSUE-…" and skip the dead ends.

### B. LOG (record a newly solved problem)
Trigger: a non-trivial problem has been root-caused (ideally fixed), or the user asks to save it.

1. **Read** `~/.claude/ISSUES_LOG.md`. If it doesn't exist, create it with a title line
   (`# ISSUES LOG — known problems & how they were actually solved`), one line saying to search it
   before debugging, and the line `**Entry format:** newest first.`
2. **Dedup:** check whether this problem (by signature/root cause) is already logged. If a close
   match exists, **update** that entry rather than adding a duplicate; note what's new.
3. **Gather the facts** from the conversation (ask the user only for what's genuinely unknown):
   - What was observed (exact error strings / commands — these become the greppable `Signature:`).
   - Which obvious hypotheses turned out **wrong** (the most valuable part).
   - The **true** root cause.
   - The fix (commands / config), and any prevention / follow-up.
   Before writing, take every credential out of what you gathered. A password, token, key,
   `Authorization` value or the password part of a connection string becomes `<redacted: what it
   was>`; name where it is kept, never its value. The rest of an error string still matches a search.
4. **Add** the new entry **above the first existing entry** (the log is newest first, as its header
   says), using a date-based id `ISSUE-YYYY-MM-DD-NN` (the date from `date -u +%F`; NN = next number
   for that day). Use the entry template below.
5. **Confirm** to the user: the id written and a one-line summary. Do NOT log trivial/transient
   things or anything already obvious from the codebase/git history — only real, re-encounterable
   problems with a non-obvious cause.

## Entry template

```markdown
## ISSUE-YYYY-MM-DD-NN — <short title: symptom → true cause>

- **Project:** <repo / system / box>
- **Signature:** <exact error strings, commands, and observable symptoms — greppable>
- **Wrong hypotheses (ruled out — don't repeat these):**
  - ❌ <the obvious guess> — <why it was wrong / how it was disproven>
- **TRUE root cause:** <what it actually was>
- **Diagnostic rule (generalizable):** <the tell / the layered approach that found it>
- **Fix:** <commands / config changes, with any backup paths>
- **Prevention:** <config/process change; links to docs or memory>
```

## Notes
- Keep entries self-contained and concise; the `Signature:` line is the index — make it match
  what a future session would actually type into grep.
- Cross-link to project docs/memory rather than duplicating long detail.
- This log is global and is read in every project. Name the project and the system so the entry makes
  sense out of context, and keep to the technical symptom, cause and fix: no customer data, no
  personal details, nothing from a `restricted` project beyond that.
