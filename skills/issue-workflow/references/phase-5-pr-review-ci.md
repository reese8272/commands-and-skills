# Phase 5 - PR, review, CI

The pull request is the unit of change control. Everything a reviewer, a future debugger, or an auditor needs lives
in it, not in chat.

## 1. Open the PR (`pr-then-promote` and `trunk-pr`; `direct-push` and `manual` go to section 6)

1. Commit per `commit_style`. Ask the user once before the first push: "Push `<branch>` and open the PR against
   `<base_branch>`?" That yes covers this push, opening the PR, and later fix pushes to the same PR branch; the
   merge is asked for separately. Then push the branch and open the PR against `base_branch` with the body built from
   `assets/pr-body.md` (Summary with the tracker link, Risk tier, Test plan with real counts, Rollback, Verify after
   merge). Obey `text_rules` in the body.
2. Keep the diff reviewable: roughly one concern, a few hundred lines; split it when it is not.
3. Record `<!-- pr: n=<num> base=<base_branch> head=<sha> ... -->` in the run record as soon as the PR exists; add a
   new `pr:` line every time the head changes.
4. If `gh pr edit` fails with a GraphQL projectCards error (a known trap), PATCH the body through `gh api` instead.

## 2. Wait for CI on the current head SHA

Required checks must pass on the latest commit, not on an earlier push. Use `gh pr checks <n>` or
`gh run list --commit <sha> --json databaseId,conclusion,headSha` and fill in `ci_run=`, `ci_head=`, `ci=` on the
`pr:` marker. A red run is read, not retried blindly: fix, push, and wait again on the new SHA. Never merge red,
never merge on a green that belongs to an older SHA.

## 3. Triage the review bot

When `ci.review_bot` names a marker, read that comment in full. For every finding decide: fixed (push, new SHA,
wait again) or dismissed with a reason that survives a read of the code. Never copy its scores anywhere; the bot
over-reports and its numbers are not evidence. Record `<!-- review: source=bot findings=N fixed=M dismissed=K -->`.

## 4. Fresh-context reviews (tier T1 and up)

Run `/code-review` and `/security-review` on the diff as fresh-context subagents: give them the diff, the brief, and
the tier, not your conclusions. Triage their findings the same way and record a `review:` marker per source. The
author's self-review is not independent; this is.

Also invoke `/test-gaps origin/<base_branch>` (it runs in its own context, so the base is all it can be given;
when the repository is not the session's folder, add the absolute path of `repo_dir` after the ref). It lists behaviour the diff
changes that no test covers, ranked by how much it matters, and errors that are swallowed. Triage it the same way and record
`<!-- review: source=test-gaps findings=N fixed=M dismissed=K -->`.

Optional, when `python3 -B /home/reese/.claude/scripts/registry.py resolve --cwd '<absolute path of repo_dir>'`
prints `second_vendor: allow` **and the user says yes to sending this diff** (give the size and the most it can
cost from a `--dry-run` when asking): a second-vendor read of the diff. `python3 -B /home/reese/.claude/scripts/second_opinion.py diff --cwd '<absolute path of repo_dir>' --base origin/<base_branch>`. Triage its findings like a bot's:
verify each against the code, fix or dismiss with a reason (an unconfirmable finding is dismissed as
unverifiable), and record `<!-- review: source=second-vendor findings=N fixed=M dismissed=K -->`.
An exit of 3, 10 or 11 is a one-line note and the run continues. It is never a merge gate and never
a substitute for `/code-review` and `/security-review`.

## 5. Merge, one at a time

Merge only on the user's explicit approval of this PR at its current head. "Merge it once CI passes" pre-approves
the merge of the head that existed when it was said: if the head changes afterwards (a fix, a rebase), say what
changed and ask again. Use the
repo's merge method. Merge one PR at a time and, when the base branch auto-deploys, wait for that deploy run to
finish before merging anything else: stacked merges have raced the deploy twice. Fill in `merged=<sha>` on the
`pr:` marker and stamp `<!-- phase: 5 done=<ts> -->`.

## 6. When there is no pull request (`direct-push` and `manual`)

The reviews still happen; only the place changes.

1. Commits stay local. Nothing is pushed in this phase.
2. Tier T1 and up: run section 4 on the local change (`git -C <repo_dir> diff origin/<base_branch>..HEAD`;
   in a repository with no remote, `<base_branch>` itself wherever this file says `origin/<base_branch>`),
   triage the findings and record a `review:` marker per source, exactly as for a PR.
3. `direct-push`: ask the user to approve the push up to one named commit, the tip of the local work ("Push
   `<short sha>` to `<base_branch>`? It carries N commits.") and quote the answer in the run record. The
   approval covers the work up to that commit only: a commit made after it voids it, so ask again.
4. `manual`: you do not ship. Write one `<!-- handoff: env=<name> to="<person>" at=<ts> -->` for each
   environment the overlay lists (`env=release` when it lists none), and the exact steps they run.
5. Stamp `<!-- phase: 5 done=<ts> -->`.

Gate: PR body complete · CI green on the final head SHA · bot and fresh-context findings (and second-vendor findings when it ran) each fixed or
dismissed with a reason · merge approved for the final head · one merge in flight. With no PR: the same reviews
done on the local change · `direct-push`: the push of the final commit approved by name · `manual`: handoff written.

Sources: required checks on the latest SHA (https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches);
Google code review standard and speed (https://google.github.io/eng-practices/review/reviewer/standard.html,
https://google.github.io/eng-practices/review/reviewer/speed.html); ISSUES_LOG 2026-06-22-02 and 2026-09-23-01 (stacked
merges, concurrent deploys).
