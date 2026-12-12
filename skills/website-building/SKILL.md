---
name: website-building
description: >-
  Professional standards for building or auditing a small-business website: one universal core
  (design, content, conversion, WCAG 2.2 AA accessibility, Core Web Vitals, SEO, privacy and
  security), an interaction layer (states, feedback timing, motion, scroll, touch, keyboard,
  modern native CSS/HTML features, component specs), thin modules for store, lead-gen/service,
  booking and portfolio sites, and guidance for big-company styling and larger organisations. Use
  when building, redesigning, reviewing or quoting a client website or landing page, when adding
  UX effects or animation, when choosing a website stack, or when /website runs. Turns
  "professional" into pass/fail checks.
last_verified: 2026-12-08
---

<!-- This is the only copy. Project specifics come from the project profile
     (<project>/.claude/profile.md, section "## website-building"), never from a project copy of
     this skill. The references were split from two research reports: "Professional Website
     Standards for a Claude Code Skill: Universal Core + Thin Modules" (checked 2026-12-07) and
     "Interaction Layer Standards for Client Websites" (checked 2026-12-08: interaction.md,
     components.md, enterprise.md, and the interaction sections of anti-patterns.md and
     checklist.md). The closing paragraph of references/store.md is a house rule added 2026-12-08.
     Re-verify the perishable facts (thresholds, pass rates, prices, legal thresholds, browser
     support) when last_verified is more than 90 days old; browser support moves fastest. -->

# Website building: one core, thin modules

About 80–85% of what makes a small-business site professional is the same whatever it sells.
Every site gets the **universal core**. Then add **exactly the modules** its type needs. Only the
store module changes foundations (checkout, payments, PCI scope, platform).

For visual direction this skill's `DESIGN.md` step governs; another design skill (such as
frontend-design) may help with execution but does not override a rule here.

## Evidence labels

- **[E]**: a standard or published research (W3C, Google, Baymard, NN/g, WebAIM, HTTP Archive).
  Follow without exception.
- **[C]**: professional convention. A default; override it only with a stated reason, recorded in
  the site's `DECISIONS.md`.

## What to read, and when

| Situation | Read |
|---|---|
| Every site, always | `references/core.md`, `references/interaction.md` and `references/anti-patterns.md` |
| Building or reviewing a component (nav, modal, form, tabs, gallery, cart, consent banner…) | `references/components.md` (also holds each module's interaction additions) |
| The client wants a "big-company" look, or is a larger organisation (many editors, EU customers, A/B testing, several teams) | `references/enterprise.md` |
| Sells products online | `references/store.md` (thick module: replaces the stack default) |
| Wants calls, quotes or enquiries (local or service business) | `references/lead-gen.md` |
| Customers book appointments | `references/booking.md` |
| Sells by showing past work | `references/portfolio.md` |
| Choosing the stack, hosting, CMS, integrations, or quoting running costs | `references/stack.md` |
| Before calling a site done, and for the maintenance plan | `references/checklist.md` |
| A number is going in front of a client, or a rule seems out of date | `references/sources.md` |

Most sites take one or two modules (a plumber is lead-gen; a salon is lead-gen + booking).

## Non-negotiables ([E] rules and the law, on one screen)

- **Accessibility: WCAG 2.2 AA.** Text contrast ≥ 4.5:1 (large text ≥ 3:1); UI parts and focus
  ≥ 3:1; never color alone. Fix the big six first: contrast, alt text, form labels, empty links,
  empty buttons, `<html lang>`. Visible `<label>` on every field, `autocomplete` on personal data,
  text errors next to the field, never make people re-enter what they already gave. Keyboard-
  operable with visible focus, skip link first, sticky header never hides focus. Nav, help and
  footer in the same order on every page. Targets ≥ 24×24 px. Works at 320 px wide, at 200% zoom
  and with the text-spacing override. Body line length 50–75 characters, never over 80. No
  auto-moving content over 5 s without pause; nothing flashes over 3 times a second; no puzzle
  CAPTCHA. Native HTML before ARIA. **Never an overlay widget.** Automated tests plus a manual
  keyboard and screen-reader pass.
- **Performance: Core Web Vitals "good".** The goal is field data at p75: LCP ≤ 2.5 s,
  INP ≤ 200 ms, CLS ≤ 0.1. A new site has no field data, so the launch gate is lab Lighthouse
  mobile: LCP ≤ 2.5 s, CLS ≤ 0.1, TBT ≤ 200 ms; confirm field p75 after 28 days live (small sites
  may never get CrUX data). LCP image is an `<img>` in the initial HTML with
  `fetchpriority="high"`, never lazy. Every image has width and height (or `aspect-ratio`). Static
  or server rendering; never client-rendered marketing content.
- **SEO:** self-referencing canonical, generated `sitemap.xml` referenced in `robots.txt`, JSON-LD
  that matches the visible content. No `llms.txt` or AI-only pages for Google: AI features need
  only SEO fundamentals.
- **Privacy and payments:** a privacy policy wherever personal data is collected (CalOPPA). Card
  data never touches our servers: hosted checkout or processor iframe, validated on SAQ A, plus the
  provider's written confirmation that the site is not susceptible to script attacks (2025 rule).
- **Honesty (FTC law, labelled [C] in the research):** every number, rating, client count and
  testimonial is real and verified by the client. No invented stats, no AI-written reviews.
- **Interaction:** pressed feedback within 100 ms; INP ≤ 200 ms (handlers under 50 ms, feedback
  painted first). `:focus-visible` ring, never `outline: none` without a replacement. `<a>` to
  navigate, `<button>` to act, never `<div onclick>`. Animate only transform and opacity (plus
  colors and shadow on states); never animate the LCP element. Under reduced motion, replace
  movement with an instant change or a short fade. No scroll-jacking, no smooth-scroll library.
  Never disable pinch-zoom. Hover is an enhancement only, never the only way to reach anything.
  Every drag has a tap alternative; activate on click, not pointer-down. Tooltips are dismissible,
  hoverable and persistent. Site nav uses disclosure buttons, not `role="menu"`. Consent choices
  are symmetric, nothing pre-checked; no fake countdowns or hidden fees.

House defaults worth remembering without opening a file ([C]): body text 16–18 px, line-height
1.5–1.7, `max-width: 65ch`; at most 2 typefaces and 3 weights; 8 px spacing scale; one accent
color; ≤ 7 nav items; 44×44 px for primary controls; one primary CTA per page, written verb +
object; homepage budget ≤ 1 MB and ≤ 150 KB JS. Interaction tokens from `references/interaction.md`
§2.0: 100–150 ms state changes, 200–300 ms enters, exits about 70% of the enter, Material 3
easing, a 2px ring with 2px offset and a two-color halo; native `<dialog>`, popover,
`<details name>` before any JS library; animation JS 0 KB on a small-business site. Stack: Astro static on a CDN host for business
sites; Shopify for a new store, while a platform the client already sells on is kept by default
(`references/store.md`).

## How to build with it

1. **Brief.** Know the business, the customer, the one action the site exists to get, the site
   type(s), the brand assets, who edits content after launch, and any platform the client already
   uses. Missing facts are asked for, never invented.
2. **Choose modules** from the table above and say which, in one line.
3. **Decide the design in writing before any code.** Write a `DESIGN.md` in the site project with
   explicit values: hex colors with their contrast ratios, the named typeface pairing, the type and
   spacing scales, radius, shadow, icon set, image aspect ratios, and the motion and state tokens
   (start from `references/interaction.md` §2.0; the focus color comes from the brand palette and
   is checked at ≥ 3:1). Adjectives ("clean, modern") are
   not decisions; models left to adjectives converge on Inter, purple gradients and three icon
   cards (`references/anti-patterns.md`). Derive the palette from the client's brand.
4. **Build to the core, then the modules.** Tokens in one file; no off-scale values. Real copy and
   real photos from the client; mark anything missing as a visible TODO for the client, never
   lorem ipsum or a stock "team" photo.
5. **Verify as pass/fail.** Run `references/checklist.md` with tools an agent can run (below).
   Mark every item **pass, fail, N/A (with the reason) or not checked**: on a hosted platform
   (Shopify, Fourthwall, Wix) items such as the lockfile, `npm audit`, self-hosted fonts or header
   grades are often out of our control, and that is N/A, not a failure. Report the count first
   ("38 of 41 applicable pass; 3 not checked"), then each failure with its fix. Say whether
   performance numbers are lab or field.
6. **Hand off.** Client owns every account (domain, host, analytics, Search Console, Business
   Profile, store). Leave the maintenance schedule from the checklist.

### Checks an agent can run

**First choice: the `chrome-devtools` MCP server, when it is connected** (its tools are named
`mcp__chrome-devtools__*`). It runs real headless Chrome with a fresh profile each session:

- `performance_start_trace` with reload, then `performance_analyze_insight`: lab LCP and CLS
  broken into their parts, render-blocking resources with estimated savings, the network chain,
  and CrUX field p75 where Google has it. This is the performance check.
- `lighthouse_audit`: accessibility, SEO and best-practice scores with the failing elements.
- Network and console listings (third-party scripts, page weight, errors), screenshots, and
  mobile and slow-network emulation for the 320 px and reflow checks.
- Keyboard checks: press Tab through the page and screenshot the focus ring at each stop. This
  covers focus order and visibility. It is not a screen-reader pass; that still needs a person.

If it is not connected, use the fallbacks below. Node tools need Node 22 or newer (on this
machine: `source ~/.nvm/nvm.sh; nvm use 22`, then confirm `node -v`).

For building with Astro, the `astro-docs` MCP server (when connected) searches the current Astro
documentation; use it instead of memory for any Astro API or config question.

- Lab and field performance, plus Lighthouse accessibility and SEO: the PageSpeed Insights API,
  `https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=<url>&strategy=mobile&category=performance&category=accessibility&category=seo`
  (free, no install), or `npx lighthouse <url>` locally.
- Accessibility rules: `npx @axe-core/cli <url>`, or axe through Playwright for pages behind
  interaction.
- Security headers and HTTPS: `curl -sI <url>` and compare against `references/core.md` §7.
- Structured data: the JSON-LD blocks checked against schema.org (validator.schema.org) and
  Google's documented required fields. The Rich Results Test is a page Reese runs by hand.
- Links and placeholders: a link checker over the built site, plus a search of the source for
  `href="#"`, `lorem`, `TODO` and `Your Company`.
- Keyboard and screen-reader passes need a person, or a browser the agent drives. If neither is
  available, mark them not checked; never mark them pass.

## Auditing an existing site

Same checklist, read-only. First identify the site type(s) from the site itself and read those
modules. Rank failures by risk: accessibility and legal first, then checkout friction and
performance, then the rest. Every finding has evidence (a tool score, the failing element, a
screenshot) and none is overstated; an audit of a prospect's site is a sales document.

**On a site we do not control, checks are passive only:** no form submissions, orders, sign-ups,
account creation, vulnerability scanners or load tests. Mark those items "not checked from
outside". Change nothing on the target; the report is written to the client's own folder.

## When the client wants to break an [E] rule

Explain the rule and its evidence in plain words and offer the compliant way to get what they
want. If they still insist, stop and ask Reese. Record the outcome in the site's `DECISIONS.md`.

## Never

- Lower an [E] rule to make something pass, or claim a check passed that was not run.
- Ship a half-designed dark mode, an auto-playing carousel hero, a page-load pop-up, or `href="#"`.
- Deploy, point DNS, push, merge, or send anything to the client without its own approval.
