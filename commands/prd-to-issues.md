Break the PRD above into small, independently shippable GitHub issues.

## Rules
- Each issue must be a vertical slice — it can be built, tested, and merged without depending on other issues in this list.
- No issue should take more than a few hours of focused work. If it would, split it.
- Order issues by dependency (what must exist before this can start).
- Do not create issues for things that are out of scope in the PRD.

## Output Format per Issue

**Issue N: [Short title]**
**Depends on**: [Issue number(s) or "none"]

**What**: One sentence description of the deliverable.
**Why**: One sentence on why this slice matters.
**Acceptance criteria**:
- [ ] Specific testable condition
- [ ] Specific testable condition

---

After all issues, include a one-line implementation order recommendation.
