<!-- Split from the research "Interaction Layer Standards for Client Websites" (checked 2026-12-08).
     Read when a client wants a "big-company" look, or is itself a larger organisation. -->

# Major-company principles and scaling up

## 6.1 Cross-design-system comparison

| Dimension | Material 3 | Fluent 2 | Carbon v11 | Apple HIG | GOV.UK / USWDS | Convergence |
|---|---|---|---|---|---|---|
| Durations | 50–600ms, 12 steps | 50–500ms, 8 steps | 70/110/150/240/400/700ms | Brief, spring-based | Minimal motion | **150–300ms for UI** |
| Easing | `(0.2,0,0,1)`; decel `(0,0,0,1)`; accel `(0.3,0,1,1)` | curveDecelerateMid etc. | Productive `(0.2,0,0.38,0.9)` | Springs | — | **Decelerate in, accelerate out** |
| Focus ring | State layer + ring | 2px stroke | 2px inset border | System ring | GOV.UK 3px yellow #ffdd00 + black | **≥2px, ≥3:1** |
| Button states | Overlay 8/10/10/16% | Color-step tokens | Color-step tokens | System materials | Color + underline | Hover subtle, pressed stronger |
| Touch target | 48dp | — | — | 44pt | 44px | **44–48px** |
| Spacing base | 4dp | 4px | 8px | 8pt-ish | 5px / 8px | **4 or 8** |
| Breakpoints | 600/840/1200/1600 | — | 320/672/1056/1312/1584 | Size classes | 641/1020 (GOV.UK) | Brand choice |
| Elevation | Tonal, 6 levels | Shadow ramp | Mostly flat | Materials/blur | Flat | Brand choice |
| Radius | Shape scale | 2–8px | 0 | Continuous | 0 | Brand choice |

*Carbon PR #24032 proposes v12 duration changes (fast-01 70→80ms, slow-02 700→520ms), so treat Carbon numbers as in flux. Microsoft Learn's token reference lists Fluent `curveDecelerateMid` as `cubic-bezier(0,0,0,1)`; some secondary sources say `(0.1,0.9,0.2,1)`. Follow Microsoft Learn.*

## 6.2 High-confidence rules where the systems agree

1. Every interactive element has token-driven hover, focus, pressed and disabled states.
2. State feedback is ≤150ms; UI transitions are 150–300ms; nothing routine exceeds 500ms.
3. Decelerate in, accelerate out, standard curve for movement; no linear movement.
4. Motion must have a purpose and must honor reduced-motion.
5. Focus rings are ≥2px and high-contrast.
6. Touch targets are ≥44px.
7. Spacing on a 4/8px grid.
8. Tokens are tiered: primitive → semantic → component.

## 6.3 "Premium feel": ranked by impact ÷ effort for a solo developer

1. **Complete, consistent states on every control** (high impact, low effort).
2. **Sub-100ms response and fast navigation** (prefetch or Speculation Rules, zero layout shift) (high, low).
3. **Restraint:** one accent color, one motion vocabulary (high, low).
4. **Real photography and video of the business** (high, medium).
5. **Typography detail** (`text-wrap: balance`, real fonts) (medium, low).
6. **Spatial consistency** in radius, spacing and alignment (medium, low).
7. **Micro-interaction polish** (medium, low).
8. **View transitions** (medium, medium).
9. **Scroll-linked storytelling or WebGL** (low to uncertain, high).

When a client asks for their site to "feel like Apple / Stripe / Linear", work down this list from
the top. Most of the feel comes from items 1–6.

## 6.4 Observed big-site techniques, sorted

The research did not collect fresh CrUX or PageSpeed field data for Apple, Stripe, Linear and similar sites. Measure with the CrUX API (or the `chrome-devtools` MCP trace) before citing numbers to clients.

- **Imitate at small scale:** bento grids with subtle hover lift, consistent micro-interactions, native view transitions, speculation-rules prefetch, sticky sub-nav, short muted loops with posters, balanced headlines, dark-mode parity.
- **Imitate with care:** CSS scroll-driven reveals and progress, sticky chapter sections, animated gradient backgrounds (paint cost), custom cursors (never hide the system cursor), hero video (poster = LCP).
- **Don't imitate without a team and budget:** scroll-pinned canvas or image-sequence product reveals (Apple-style), WebGL heroes, smooth-scroll hijacking, letter-by-letter text animation everywhere.

There is no public A/B evidence that these techniques drive the brands' results. Product, brand equity and traffic explain them better.

## 6.5 Design tokens

The W3C Design Tokens Community Group published its **first stable spec, 2025.10, on October 28, 2025**. It is a Community Group report, not a W3C Recommendation, and Style Dictionary v4 supports it. For a code-first project:
- Keep `primitive.tokens.json`, `semantic.tokens.json` (e.g., `motion.duration.enter`) and an optional `component.tokens.json`.
- Compile to CSS custom properties.
- Components reference semantic tokens only.

For a small site a single CSS tokens file (`interaction.md` §2.0 plus the core's color, type and
spacing tokens) is enough; move to DTCG JSON when a second product or a second developer shares
the tokens.

# 7. Scaling up (larger clients)

**Transfers unchanged:**
- every rule in `interaction.md` and `components.md`;
- the WCAG 2.2 AA baseline;
- CWV thresholds;
- native-first components;
- the reduced-motion policy;
- dark-pattern bans.

**Defaults that change:**
- **Stack:** move to Next.js/React when there is authenticated app UI, heavy personalization, many teams sharing components, or edge i18n. Keep marketing pages static.
- **Budgets:** per-route JS budgets enforced in CI, plus third-party governance.
- **CMS:** headless, with roles, workflows and localization.
- **Legal:**
  - **EAA:** applies since June 28, 2025 to covered services, e-commerce included, sold to EU consumers, including by US companies. Microenterprises providing services (fewer than 10 staff **and** turnover or balance sheet ≤€2M) are exempt under Article 4(5). One secondary source claims non-EU firms can't use the exemption, but the directive text has no such limit. EN 301 549 v4.1.1 (September 2026) tracks WCAG 2.2.
  - **FTC click-to-cancel:** the rule was vacated by the Eighth Circuit on July 8, 2025. The FTC published an ANPRM on March 13, 2026, and no new rule exists. The FTC still enforces the same conduct under Section 5 and ROSCA (Jones Day, May 2026), and state auto-renewal laws apply.
- **i18n/RTL:** logical properties from day one and 30–40% text expansion room.
- **Experimentation:** server-side or edge A/B testing; client-side anti-flicker snippets hurt LCP.
- **Accessibility program:** VPAT/ACR and annual audits.
- **Security:** SOC 2 vendors, CSP, pen tests.
- **Design system governance:** contribution model, versioning, deprecation policy.

**Validation:**
- Qualitative usability: Nielsen and Landauer's 1993 model says 5 users per round find about 85% of problems, and NN/g advises three rounds of 5 rather than one study of 15. Solo developers can do this.
- A/B tests: need a precomputed sample size and ≥2 business cycles. Most small clients lack the traffic, so solo developers should compare before and after with RUM (the `web-vitals` library).

**Scale-up checklist:**
1. DTCG tokens plus a component library.
2. A CI performance budget.
3. RUM with INP attribution.
4. ACR plus an audit cadence.
5. Consent-gated tags.
6. i18n/RTL.
7. Server-side experimentation.
8. EAA, state privacy and FTC review.
9. A governance doc.
10. Content ops workflows.

Legal items here (EAA, FTC, state privacy) are research findings, not legal advice: a client near
a threshold confirms with their counsel.
