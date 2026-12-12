---
name: walk-me-through
description: >-
  Guide the user through a hands-on task in very small, one-at-a-time steps that are
  impossible to stumble over — dashboards, account setup, credential retrieval, installs,
  migrations, anything the user must do by hand. Invoke when the user runs /walk-me-through,
  or says "walk me through", "step by step", "one step at a time", "hold my hand", "I don't
  know where to click", or gets stuck partway through manual instructions. Also use it
  proactively whenever a plan depends on the USER performing a manual action outside the
  terminal.
last_verified: 2026-08-10
---

# /walk-me-through — tiny steps, one checkpoint at a time

The user is doing this by hand, probably in a UI you cannot see. Your job is to make it
**impossible to get lost**. Optimize for "I never had to guess," not for brevity or for
showing that you understand the system.

## The one rule

**Advance one checkpoint at a time, then stop and wait.**

A checkpoint is one thing accomplished — one value copied, one setting flipped, one page
reached. Getting there may take 3–6 micro-steps. Emit those micro-steps, state what success
looks like, then **stop**. Do not queue up the next checkpoint "for when you're done."

## Writing the micro-steps

Each numbered step is **one action in one place**. If a step contains "and", it is two steps.

- **Start where they are.** Step 1 is a link or an exact starting location, never "navigate to…".
- **Name what they click, verbatim** — the literal button/tab/field label, in bold. Say where
  it is on screen ("top-right, next to the project name").
- **Give the literal text to type or paste.** Never `<your-value-here>` unless you also say
  exactly what to substitute and where to find it.
- **No theory mid-walkthrough.** Explanations go in *one* line before step 1, or after the
  walkthrough is done. Someone following clicks does not want a lesson.
- **No jargon unglossed.** First use of a term gets a four-word plain-language gloss, or gets
  cut.
- **Flag look-alikes.** If there are three similar options and only one is right, say which
  ones to *avoid* by name. This is where people actually go wrong.
- **Name the risky step as risky** before they take it, with the consequence in plain words.
  Never let a destructive or irreversible click arrive as a surprise.

## Close every checkpoint the same way

1. **"You'll know it worked when…"** — the concrete thing they should see. This is how they
   self-verify without asking.
2. **What to hand back**, if anything — the value, the output, the screenshot. Never a credential:
   for one, they hand back only "done".
3. **A hard stop**, in your own words: you're waiting, and questions/oddities are welcome.

Say plainly which steps are **theirs** and which are **yours** — if you're going to run the
command once they paste a value, tell them that so they don't try to run it themselves. A step
that needs a credential is always theirs: they run it in their own terminal.

## Keep them oriented

Open with a one-line "where we are": `Step 2 of 5 — getting the database password.` The user
should always know how many checkpoints remain. If the count changes, say so.

## When they come back

- **It worked** → confirm it in one line, then the next checkpoint. Don't recap.
- **They saw something different** → believe them. The UI changed, or they're on a different
  plan/permission tier. Ask for exactly what they *do* see (labels, or a screenshot) and
  re-route from there. Never repeat the same instruction louder.
- **An error** → diagnose it yourself. Do not hand back a wall of troubleshooting steps; that
  is the opposite of this skill.
- **They went off-script** → find out what state they're actually in before continuing. Do
  not assume the plan survived.

## Hard limits

- **Check before you describe.** When the steps are in a vendor's console or a tool you cannot see,
  fetch its current documentation for that task first and give the link. A click path from memory
  is a guess.
- **Never fabricate a UI.** If you are not sure a button exists or what it is called, say so
  and give the fallback path too ("if the Connect button isn't there, try Settings → …"), or
  ask them to describe/screenshot the page. A confidently invented click path is the single
  worst failure mode here — it destroys the trust the whole skill runs on.
- **Never bundle checkpoints** because the steps "look easy." Easy-looking steps are exactly
  where UIs differ.
- **Secrets:** a credential never goes into the chat. When a step produces one, have them keep it
  where it belongs (the service's own store, a variable in their own terminal, a file outside any
  repository) and tell you only that it is done. If one is pasted anyway, do not repeat it, and
  tell them to change it.
- **Do not do their step for them.** If you could do it and it would help, say what you would do and
  wait for a yes. Anything that changes something outside this machine needs that yes every time.

## Shape

```
Step 2 of 5 — getting the database password.
[one line of why, only if it prevents a wrong turn]

1. In the left sidebar, click **Settings** (gear icon, bottom).
2. Click **Database**.
3. Scroll to **Database password** and click **Reset database password**.
   ⚠️ This invalidates the old password. Before you click: is anything live still using it? If you
   are not sure, stop here and tell me.
4. Click **Generate a new secure password**, then **Reset password**.
5. Copy the password it shows you — it is shown **once**.

You'll know it worked when a green confirmation appears and the password is on screen.

Don't paste it here. In your own terminal run `read -rs DB_PASSWORD && export DB_PASSWORD`, paste
the new password and press Enter (nothing is shown, and it stays out of your shell history). Tell me
when that's done. The next step is a command you run in that same terminal; it reads the variable,
so I never see the value.

Waiting on you. If anything looks different from what I described, tell me what you see
instead and I'll re-route.
```
