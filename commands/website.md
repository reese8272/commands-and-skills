---
description: Build, redesign or audit a client website, including its interaction and UX effects. Loads the website-building skill for the principles, then shapes the details around this client's needs.
argument-hint: "<client name or brief> | audit <url or path>"
---

Use the **website-building** skill to understand the principles, then use this client's specific
requests to build the details. The skill decides *how well* things are built (accessibility,
performance, SEO, security, design discipline, and how every control responds, moves and can be
reached by keyboard and touch); the client decides *what* gets built (pages, offer, words, look,
the feel they are after, the one action the site exists for). When the two conflict, an [E] rule wins
and a [C] default bends, with the reason written down.

Request: $ARGUMENTS

If the request is empty, ask which client to build for, or which URL to audit, and stop.

## 1. Load the principles

1. Read `~/.claude/skills/website-building/SKILL.md`, then `references/core.md`,
   `references/interaction.md` and `references/anti-patterns.md`. Read the module files once the
   site type is known: in section 3 when building, or from the target itself in section 5 when
   auditing. Read `references/components.md` before building or judging any component, and
   `references/enterprise.md` when the client wants a big-company feel or is a larger
   organisation.
2. Load the project profile (the registry rule). Read its `## Project` and `## website-building`
   sections. A profile fact replaces a skill default; it never relaxes an [E] rule.
3. If the first word of the request is `audit`, go to section 5.

## 2. Gather this client's specifics

Look before asking: the client's folder (intake file, notes, emails already in the project), the
existing site if there is one, brand assets on hand. Then list what is still missing out of:

- the business and who its customer is, in the client's words
- the one primary action (call, quote request, booking, purchase, enquiry)
- site type(s): store, lead-gen/service, booking, portfolio
- pages wanted, and any existing URLs that need 301 redirects
- brand: logo, colors, typefaces, photos; or permission to propose them
- the feel they want: two or three sites they admire, and what they like about each. Translate
  "make it feel like Apple" through `references/enterprise.md` §6.3 (states, speed, restraint and
  real media first; WebGL and scroll storytelling last, and only with the budget for them)
- scale: one owner editing, or several editors, teams, languages, EU customers or A/B testing
  (any of these brings in `references/enterprise.md` §7)
- rights: licences for every photo and font, and any trademark or team name used on the site or
  on products
- platform already in use (store, booking tool, email list, CMS)
- accounts: who owns the domain registrar, DNS, hosting, analytics and Search Console, and
  whether we have access (a redesign needs the old analytics as a baseline)
- who edits content after launch, and how often
- service area and location, whether the street address may be shown (a service-area business
  may have no shopfront), and whether EU/UK visitors matter
- who supplies the legal pages (privacy, terms, returns); an agent's draft is only a draft
- real proof available: reviews with permission, client logos, credentials, case results
- deadline and the budget line it is quoted against

Ask for the missing items in one batch, each with a recommended answer. Never invent a fact,
a testimonial or a number to fill a gap.

## 3. Write the plan and get it agreed

The site's code lives in its own project folder and repository, never in a folder whose rules
forbid git. If none exists yet, recommend `~/workspace/<client>-site` and ask. As part of the plan,
propose registering it in `~/.claude/registry/projects.toml` with a `.claude/profile.md` whose
`## website-building` section names the commissioning business's rules for client-facing work
(for Ludwick Solutions: the gates in `~/workspace/LLC/CLAUDE.md`), so those rules are still seen
when work happens inside the new repository.

**The site repository holds only what the site will show:** modules, pages, `DESIGN.md`, content
still owed. Budget, quote, contacts and intake answers stay in the client's folder in the business
workspace.

The plan holds:

- the modules chosen and why, in one line
- the page list and the homepage section order, adapted from the core anatomy to this client
- the stack: the skill's default, or the client's existing platform, with any deviation in the
  site's `DECISIONS.md`
- `DESIGN.md`: explicit tokens (hex colors with contrast ratios, named typefaces, type and
  spacing scales, radius, icon set, image ratios) taken from the client's brand, plus the motion,
  state and focus tokens from `references/interaction.md` §2.0
- the effects list: every animation or interactive effect planned, each with its purpose
  (feedback, orientation, continuity or attention), the native feature it uses, its fallback, and
  its reduced-motion version. An effect with no purpose is cut
- content still owed by the client, as a list they can work through

Show Reese the plan and wait for his yes. After that, build without checking in at every step.

## 4. Build and verify

Build to the core, then the chosen modules. Real content only; anything the client still owes is
a visible TODO, never placeholder copy. Then run `references/checklist.md` as the skill describes:
each item pass, fail, N/A with a reason, or not checked; the count first, then each failure with
its fix. Before the site is called done, a second agent with fresh context (`model: opus`)
reviews it against the checklist, and its findings are checked against the site before anything
changes.

If the client insists on something that breaks an [E] rule, follow the skill's procedure: explain,
offer the compliant alternative, then ask Reese, and record the outcome.

## 5. Audit mode (`audit <url or path>`)

Identify the site type(s) from the target and read those modules. Run the skill's audit procedure:
passive checks only on a site we do not control (no form submissions, orders, sign-ups, scanners
or load tests), evidence for every finding, ranked accessibility and legal first, the count first.
Change nothing on the target. Write the report to the client's folder (for example
`clients/<name>/audit-<date>.md` in the LLC workspace, date from `date -u +%F`), and follow the
project's gate before anything goes to the prospect.

## Never without its own approval

Deploying, pointing DNS, pushing, opening a pull request, merging, creating accounts for the
client, or sending the client anything. Say what is ready and what approving it would do.
