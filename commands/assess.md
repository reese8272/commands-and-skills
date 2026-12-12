---
description: Run the full production-readiness assessment (Layer 0 gates + per-module subagents + scale verdict)
---

Run the **production-assessment** skill end to end.

1. Read `~/.claude/skills/production-assessment/SKILL.md` and follow it exactly. It loads the
   project profile for the module list, the Layer-0 script, the domain rules and the scale checklist.
   - Exception, until that repo's profile exists: a repo that still carries its own tuned
     `.claude/skills/production-assessment/SKILL.md` because its CI measures against it (creatorclip
     today). Read that copy instead and say that you did.
2. Run Layer 0 with the script the skill selects, then dispatch the Layer-1 subagents in parallel
   (one per module, each writing to `docs/assessment/modules/`), then produce the Layer-2 verdict in
   `docs/assessment/REPORT.md` and snapshot it to `docs/assessment/history/`.
3. End by showing me the VERDICT line, the ranked register top 10, and the
   diff vs the previous report.

If `$ARGUMENTS` names a single module (e.g. `worker`), assess only that module:
run Layer 0, dispatch just that one subagent, and update its findings file —
skip the full verdict regeneration.
