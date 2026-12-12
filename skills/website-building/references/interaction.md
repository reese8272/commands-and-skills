<!-- Split from the research "Interaction Layer Standards for Client Websites" (checked 2026-12-08).
     Component specs and site-type additions are in components.md; big-company and scale-up
     guidance in enterprise.md; its anti-patterns are appended to anti-patterns.md and its
     pre-launch checks to checklist.md. -->

# Interaction layer (universal module, every site)

The interaction layer adds about 120 enforceable rules to your existing core. Nearly all of them are universal. They rest on three things: one shared set of state, timing and easing tokens; native HTML and CSS primitives (`<dialog>`, popover, invoker commands, `<details name>`, anchor positioning, same-document view transitions, and scroll-driven animations, which became Baseline on October 27, 2026); and a short list of WAI-ARIA APG keyboard contracts. The big design systems agree closely on what matters for small sites: sub-300ms state feedback, decelerate-in/accelerate-out easing, a 2px+ focus ring at 3:1, and no motion without a purpose. The expensive things big brands do (WebGL, scroll-pinned storytelling, custom smooth scroll) are brand choices with little published evidence that they improve outcomes.

## TL;DR

- **Standardize on tokens plus native primitives.** Use 100–150ms for state changes, 200–300ms for enter, about 150–200ms for exit, `cubic-bezier(0.2,0,0,1)` for movement and `cubic-bezier(0,0,0,1)` for entrances. Use a 2px focus ring with 2px offset at ≥3:1. Use `<dialog>`, popover, `<details name>`, invoker commands and anchor positioning, which are all Baseline. Cross-document view transitions, `interpolate-size`, customizable `<select>`, CSS carousels and Speculation Rules are still progressive enhancement only.
- **Evidence beats spectacle.** Show no loader for waits under 1s. For 1–10s waits, use a skeleton for full-page loads and a spinner for one module. Over 10s, use a percent-done bar (NN/g). Use "Load more" rather than infinite scroll on product lists (Baymard). Above-the-fold content still gets about 57% of page-viewing time, and the first two screenfuls get 74% (NN/g "Scrolling and Attention," 2018). Never hide essentials behind hover. Never scroll-jack.
- **Transfers.** The interaction rules transfer unchanged to enterprise sites. What changes at scale is governance: tokens in DTCG 2025.10 format, a component library, RUM and A/B testing, VPAT/ACR, EAA exposure, i18n/RTL, and consent-gated analytics. Going the other way, the "premium feel" of big sites mostly comes from cheap things: consistent states, fast response, restraint, and real media.

## 1. Executive summary

**(a) What the interaction layer adds.** The core says what not to do. This module says what every control must do. It covers six things:
- the full state set and how much each state changes;
- what the UI must show at each response-time threshold;
- a motion grammar (durations by type, easing by direction, enter/exit asymmetry, stagger caps, reduced-motion substitution);
- scroll and pointer modality rules;
- APG keyboard contracts for each component;
- a modern-platform policy that replaces most small-site JS libraries with native features.

**(b) Universal vs. type-specific vs. scale-specific.** About 85% of the rules below are universal. About 10% are type-specific (store: add-to-cart, mini-cart, filters, gallery zoom; booking: date pickers, slot selection; lead-gen: multi-step forms; portfolio: lightbox and media). About 5% are scale-specific: governance, experimentation, RUM, ACR, i18n and legal.

**(c) What transfers.** Big-system rules that transfer down unchanged:
- motion tokens;
- state layers;
- focus spec;
- touch targets;
- the 4/8px spacing base;
- semantic token tiers.

Big-site techniques that do **not** transfer down: WebGL/canvas storytelling, scroll-pinned product narratives, Lenis-style smooth scrolling, and heavy video heroes. All of them need a team to keep accessible and fast. Small-site rules that transfer **up** unchanged: performance budgets, the native-first policy, the evidence-tagged defaults, and the anti-pattern table.

## 2. Interaction module (universal)

### 2.0 Paste-ready tokens

```css
:root {
  /* Durations: Material 3 / Fluent 2 / Carbon convergence */
  --dur-instant: 100ms;  /* hover, press, toggle */
  --dur-fast: 150ms;     /* color/border state changes */
  --dur-base: 200ms;     /* dropdowns, accordions, small enter */
  --dur-slow: 300ms;     /* drawers, sheets, modals in */
  --dur-page: 400ms;     /* view transitions, large expansions */

  /* Easing: Material 3 tokens */
  --ease-standard: cubic-bezier(0.2, 0, 0, 1);
  --ease-enter: cubic-bezier(0, 0, 0, 1);
  --ease-exit: cubic-bezier(0.3, 0, 1, 1);
  --ease-enter-emph: cubic-bezier(0.05, 0.7, 0.1, 1);
  --ease-exit-emph: cubic-bezier(0.3, 0, 0.8, 0.15);

  /* Focus ring: WCAG 2.4.13 geometry as house default */
  --focus-width: 2px;
  --focus-offset: 2px;
  --focus-color: #1a5fd0;  /* verify ≥3:1 vs adjacent backgrounds */
  --focus-halo: #ffffff;   /* two-color technique C40 */

  /* State layers: Material 3 opacities */
  --state-hover: 0.08;
  --state-focus: 0.10;
  --state-pressed: 0.10;
  --state-dragged: 0.16;
  --disabled-content: 0.38;
  --disabled-container: 0.12;
  --press-scale: 0.98;     /* house convention [C] */

  /* Motion distance and stagger [C] */
  --reveal-distance: 16px;
  --stagger-step: 40ms;
  --stagger-max-items: 6;
}

:focus-visible {
  outline: var(--focus-width) solid var(--focus-color);
  outline-offset: var(--focus-offset);
  box-shadow: 0 0 0 calc(var(--focus-offset) + var(--focus-width) + 2px) var(--focus-halo);
}

@media (prefers-reduced-motion: reduce) {
  :root { --reveal-distance: 0px; --stagger-step: 0ms; --press-scale: 1; }
  *, *::before, *::after {
    animation-duration: 1ms !important; animation-iteration-count: 1 !important;
    transition-duration: 1ms !important; scroll-behavior: auto !important;
  }
  .fade-ok { transition-duration: var(--dur-fast) !important; }
}
```

Use 1ms, not 0, because Firefox needs a non-zero `animation-duration` for scroll-driven animations (InfoQ on Firefox 159, December 2026).

The `--focus-color` above is a placeholder: derive it from the client's palette and check it at ≥3:1 against every background it sits on.

### 2.1 Interactive element states

- **Define every state for every control.** Buttons, links, inputs, cards, toggles and tabs each need default, hover (only under `@media (hover:hover)`), `:focus-visible`, `:active`, disabled or `aria-disabled`, and, where relevant, loading, success, error, selected/`aria-current`, and visited for in-content links. [C] Source: Material 3 state model; Carbon; Primer.
- **Make hover a one-step change.** Either move the background one step on your color scale or apply an 8% overlay (M3 hover state layer = 0.08). Transition in 100–150ms with `--ease-standard`. [C] Source: Material 3; Fluent durationFaster 100ms for hover/press feedback.
- **Make pressed immediate.** Apply a 10% overlay (M3 pressed) or `scale(0.98)` within 0–100ms. Feedback must land within the 100ms "instant" limit. [E] Source: Nielsen's 0.1s limit; RAIL "respond in under 100ms."
- **Animate only `background-color`, `color`, `border-color`, `opacity`, `transform` and `box-shadow` on states.** Never animate `width`, `height`, `padding`, `top` or `left`. [E] Source: web.dev rendering guidance; transform and opacity are compositor-only.
- **Use `:focus-visible`, not `:focus`, for rings.** Never write `outline: none` without a replacement. [E] Source: WCAG 2.4.7 (AA).
- **Ring spec:** ≥2px solid, 2px offset, ≥3:1 between focused and unfocused pixels. Use a two-color ring on mixed or photo backgrounds. This meets WCAG 2.4.13 Focus Appearance (AAA), which requires "at least as large as the area of a 2 CSS pixel thick perimeter of the unfocused component" with "a contrast ratio of at least 3:1 between the same pixels in the focused and unfocused states." Treat AAA as your house floor; AA only requires visibility (2.4.7) and not being fully hidden (2.4.11). [E]
- **Prefer `aria-disabled="true"` plus explanatory text over `disabled` on submit buttons.** The `disabled` attribute removes the button from tab order and doesn't explain why. The GOV.UK Design System says: "Disabled buttons have poor contrast and can confuse some users, so avoid them if possible." Validate on submit instead. [C, strong practitioner consensus]
- **Disabled styling** = 38% content opacity, 12% container (M3). [C]
- **Loading buttons:**
  - Fix the button width. Swap the label to a verb in progress ("Sending…") and add an inline spinner only if the wait exceeds about 1s.
  - Set `aria-busy="true"` on the form and announce completion through `role="status"`.
  - Block re-submission with an in-flight flag and server-side idempotency.

  [E for 1s threshold, NN/g; C for implementation]
- **Cursor:** `pointer` on all links and buttons, applied consistently site-wide. [C]
- **Semantics:** if it navigates, use `<a href>`; if it acts, use `<button>`. Never use `<div onclick>`. Underline in-body links. [E] Source: WCAG 1.4.1, 4.1.2; APG.
- **Selected state** must not rely on color alone. Add a weight change, indicator bar, check icon, or `aria-selected`/`aria-current` plus a visual marker. [E] Source: WCAG 1.4.1.

### 2.2 Feedback and response timing

- **Respect three limits.** Within 0.1s the result should feel instantaneous with no indicator. At 1s, flow is kept, so show subtle progress. At 10s, attention is lost, so show percent-done and a cancel option. [E] Source: NN/g "Response Times: The 3 Important Limits" (Nielsen 1993, after Miller 1968).
- **Use the right indicator for the wait.** For waits under 1s show nothing. For 1–10s full-page loads with a known layout, use a skeleton. For one module (card, video, button), use a spinner. For 10s or more, or any upload, use a percent-done or step bar. [E] Source: NN/g "Skeleton Screens 101" ("If a page takes less than 1 second to load, skeleton screens or spinners aren't necessary"; progress bars "strongly recommended" past 10s).
- **Delay any loader by 300–500ms.** Once it appears, show it for at least about 500ms to avoid flicker. [C]
- **Skeletons are not proven faster-feeling.** In Viget's 2017 test of 136 people, the skeleton screen "performed the worst by all metrics." Its average perceived wait was 2.82s, against 2.41s for a spinner and 2.29s for a blank screen. Mejtoft et al. (2018) found higher perceived speed for skeletons. Match the skeleton to the real layout, and stop the shimmer under reduced motion. [E, conflicting]
- **INP is the field metric for this layer.** Good is ≤200ms at p75 and poor is >500ms. Paint feedback first, then do the work. [E] Source: web.dev INP docs.
- **The Doherty threshold (400ms)** is a 1982 IBM productivity claim, not a web standard. Use 100ms and 200ms (INP) as targets. [C]
- **Use optimistic UI only for reversible, low-stakes actions** (like, wishlist, toggles, add-to-cart with known stock). Never use it for payments, bookings, deletions, or anything with price or inventory uncertainty. Roll back visibly on failure. [C]
- **Toasts:**
  - Use them only for non-critical confirmations ("Link copied," "Saved").
  - Never use them for actionable errors or validation.
  - Show for at least 5s, pause on hover and focus, and include a dismiss button.
  - Place them bottom-center on mobile and at a bottom corner on desktop, never over primary actions or focus.
  - Announce through a pre-existing `role="status"` container; use `role="alert"` only for urgent errors.

  [E for live-region mechanics (WCAG 4.1.3); C for durations. Material snackbars use 4–10s; Shopify Polaris toasts default to 5s.]
- **Form submit feedback:**
  - On success, replace the form with an inline confirmation and move focus to its heading.
  - On error, show an error summary at the top that links to each field, add inline messages via `aria-describedby`, and focus the summary.

  [E] Source: GOV.UK error summary pattern; WCAG 3.3.1/3.3.3.
- **Copy-to-clipboard:** swap to "Copied" for about 2s and announce via `role="status"`. [C]

### 2.3 Motion and animation

- **Duration by type:**
  - Micro-interactions: 100–150ms.
  - Small enter/exit (tooltip, dropdown, accordion): 150–250ms.
  - Drawers, sheets, modals: 250–400ms.
  - Page transitions: 250–400ms.
  - Nothing user-triggered should exceed 500ms.

  [C, convergent] Material 3 publishes short1–4 = 50/100/150/200ms, medium1–4 = 250–400ms and long1–4 = 450–600ms. Fluent 2 publishes 50/100/150/200/250/300/400/500ms. Carbon v11 publishes fast-01 70ms (micro-interactions), moderate-02 240ms (toasts, expansion) and slow-01 400ms (large expansion).
- **Scale duration with distance and area.** Important elements animate first. [C] Source: Fluent 2; Material 3.
- **Easing by direction:**
  - Entering: decelerate.
  - Exiting: accelerate.
  - On-screen movement: standard.
  - Never use `linear` except for opacity loops, progress and spinners.

  [C, all major systems agree] M3: standard `(0.2,0,0,1)`, standard-decelerate `(0,0,0,1)`, standard-accelerate `(0.3,0,1,1)`, emphasized-decelerate `(0.05,0.7,0.1,1)`, emphasized-accelerate `(0.3,0,0.8,0.15)`. Carbon productive: standard `(0.2,0,0.38,0.9)`, entrance `(0,0,0.38,0.9)`, exit `(0.2,0,1,0.9)`.
- **Make exits faster than enters.** Use about 65–75% of the enter duration (300ms in, 200ms out). [C]
- **Stagger lists by 30–50ms per item.** Cap at 6 items, keeping the total under about 300ms. Never stagger content users are waiting to read. [C]
- **Animate transform and opacity only.** Add `will-change` just before an animation and remove it after; never apply it globally. [E] Source: web.dev rendering docs.
- **Use springs only for direct manipulation** (drag release, sheet fling), via `linear()` easing (Baseline since late 2023) or JS. Material 3 Expressive's spring system is not implemented in Material Web, which falls back to easing/duration tokens. [C]
- **Legitimate purposes:** feedback, orientation, continuity (shared-element transitions) and attention (one new item). Remove decorative-only motion. Fluent 2: "If removing the animation doesn't hurt UX, remove it." [C]
- **Under `prefers-reduced-motion: reduce`, replace rather than remove.** Movement, scaling, parallax and scroll-linked transforms become an instant change or a ≤150ms opacity crossfade. Keep spinners and progress, which convey state. Stop auto-advance and shimmer. [E] Source: WCAG 2.3.3 (AAA), 2.2.2 (A).
- **Evidence on usefulness.** NN/g's guidance holds that animation helps when it gives feedback or shows spatial relationships, and hurts when it delays or distracts. There is no credible public evidence that decorative entrance animation lifts conversion. [E for principle; conversion claim unproven]

### 2.4 Scrolling behavior

- **Scroll-triggered reveals: default to none.** If used, the rules are:
  - Below-the-fold, non-LCP content only.
  - Once, not on repeat.
  - Translate ≤16–24px plus opacity, over 200–400ms with `--ease-enter`.
  - Trigger at 10–20% visibility (IntersectionObserver `threshold: 0.15`, `rootMargin: "0px 0px -10% 0px"`), or use CSS `animation-timeline: view()` with `animation-range: entry 0% entry 40%`.
  - Content must be fully visible without JS and under reduced motion.

  [C] No published evidence shows reveals improve outcomes.
- **Scroll-driven animations** became **Baseline Newly available on October 27, 2026** with Firefox 159; Chrome/Edge have had them since 115 and Safari since 26. They "run on the compositor thread" (InfoQ, December 2026). Use them for progress bars, header shrink and subtle reveals, inside `@supports (animation-timeline: view())` and a reduced-motion `no-preference` query. Don't put the `animation` shorthand after `animation-timeline`, because the shorthand resets it. They don't handle pinning. [E]
- **View Transitions:**
  - Same-document transitions are Baseline (Firefox 144, October 14, 2025), and `:active-view-transition` became Baseline on January 13, 2026.
  - **Cross-document (`@view-transition { navigation: auto; }`) is not Baseline.** It works in Chrome/Edge 126+ and Safari 18.2+. Firefox 159 doesn't ship it; it is an Interop 2026 focus area with no date. MDN lists it as "Limited availability."
  - For Astro MPAs, use native `@view-transition` (no JS; falls back to normal navigation). Use `<ClientRouter />` only for `transition:persist` or SPA-style transitions in Firefox. Astro's docs now label ClientRouter "SPA mode" and note it isn't supported with Astro's CSP feature.
  - Keep transitions ≤400ms and disable them under reduced motion.

  [E for status; C for policy]
- **Sticky headers:** keep them ≤64px desktop and ≤56px mobile (under 15% of viewport height). On mobile, hide on scroll down and reveal on scroll up after a 5–10px delta. Set `scroll-padding-top` to the header height. [E for not obscuring focus, WCAG 2.4.11 AA; C for sizes]
- **Sticky mobile CTA bars:** use only on long PDPs or service pages, ≤64px plus the safe-area inset, never stacked with a sticky header and a cookie banner. [C]
- **Scroll snap:** use `proximity` for page sections (never `mandatory` on vertical page scroll). Use `mandatory` only in horizontal carousels. [C] Source: MDN.
- **Parallax:** none by default. If a brand insists, limit it to a ≤10% differential on decorative backgrounds, off under reduced motion and on coarse pointers. NN/g documents usability problems with parallax, and it is a vestibular trigger. [E/C]
- **Scroll-jacking** (overriding scroll speed or direction, or snapping the page between panels) is always banned. Scroll-linked effects are acceptable only when native scroll speed and direction are preserved. [E] Source: NN/g "Scrolljacking 101."
- **Smooth scrolling:** set `scroll-behavior: smooth` only inside `prefers-reduced-motion: no-preference`. Add a back-to-top button only on pages over about 4 screens. [C]
- **Store PLPs:** use "Load more" plus lazy loading, not infinite scroll. Baymard found infinite scroll "can be downright harmful to usability" for search and on mobile. Restore position and loaded items on Back, using `history.pushState`. Baymard's 2016 benchmark (Christian Holst, Smashing Magazine) reported: "Of the e-commerce websites we benchmarked that have the 'Load more' button, over 90% get this wrong." Its newer return-to-same-place guideline puts the share of sites that fail at 13%. Use infinite scroll only for pure-browse feeds, backed by crawlable paginated URLs. [E]
- **The fold still matters.** NN/g's 2018 eyetracking study (120 participants, 130,000+ fixations) found 57% of viewing time above the fold and 74% in the first two screenfuls, down from 80% above the fold in 2010. Put the value proposition and primary action in screen one, and avoid false floors. [E]
- **Overscroll and restoration:** set `overscroll-behavior: contain` on modals and drawers. Keep `history.scrollRestoration = "auto"`. Avoid `unload` handlers so pages stay eligible for the back/forward cache. [E] Source: web.dev bfcache.
- **`scrollend` event** has been Baseline since Safari 26.2 (December 2025). Use it instead of debounced scroll listeners. [E]

### 2.5 Touch, pointer and input modality

- **Gate hover effects with `@media (hover: hover) and (pointer: fine)`.** Use `any-pointer: coarse` to enlarge targets on hybrid devices. Never put essential information or actions only behind hover. [E] Source: MDN; WCAG 1.4.13.
- **Never disable pinch-zoom** (`user-scalable=no` or `maximum-scale=1` fail WCAG 1.4.4). [E]
- **Single-pointer alternatives:** every drag needs a tap/click alternative (WCAG 2.5.7, AA). Every multipoint or path gesture needs a single-tap alternative (WCAG 2.5.1, A). [E]
- **Pointer cancellation:** activate on `click`, not `pointerdown`/`touchstart` (WCAG 2.5.2, A). [E]
- **Tap feedback:** use a visible `:active` state. Remove the tap highlight only if you provide your own. The 300ms tap delay is gone with `width=device-width`. Use `touch-action: manipulation` on custom controls. [E]
- **Targets:** 24×24px minimum (WCAG 2.5.8 AA), 44×44px house default (Apple HIG 44pt; Material 48dp), and ≥8px between targets. [E]
- **Thumb zones:** thumb-zone diagrams come from Steven Hoober's 2013 UXmatters study, "How Do Users Really Hold Mobile Devices?" Of 780 screen-touching observations, 49% used one hand, 36% cradled the phone and 15% used two hands. The diagrams are directional, not precise maps for modern 6.1–6.9" phones. Put primary task actions in the bottom half on mobile. [E/C]
- **Hidden nav:** NN/g found hamburger navigation reduces discoverability compared with visible links, more so on desktop. On mobile, show 2–4 top tasks visibly when you have ≤5 destinations. [E]
- **Viewport units:** use `100dvh` for full-height panels and `svh` for heroes. Use `env(safe-area-inset-*)` with `viewport-fit=cover`. [E] Source: MDN.
- **On-screen keyboard and inputs:**
  - Hide sticky bottom bars on `focusin` inside forms.
  - Use correct `type`/`inputmode`/`autocomplete`/`enterkeyhint`.
  - Use `field-sizing: content` for auto-growing textareas. It has been Baseline since June 16, 2026 (Chrome 123, Safari 26.2, Firefox 152).

  [E]
- **Keyboard:** everything works with Tab, Enter/Space, Escape and arrows. Composite widgets use one tab stop and arrow keys (roving tabindex). [E] Source: WAI-ARIA APG.

### 2.6 Interaction and performance

- **Keep every event handler under 50ms.** Paint feedback, then `await scheduler.yield()` with a `setTimeout(0)` fallback. `scheduler.yield()` ships in Chrome/Edge 129+ and Firefox 142+; **Safari does not support it** (Chrome for Developers). Guard with `globalThis.scheduler?.yield`. [E]
- **Load third-party scripts** (chat, A/B, heatmaps) after interaction or idle. They are the main INP risk on small sites. [E] Source: web.dev.
- **Never fade in or slide in the LCP element.** Transform-based entrances don't cause CLS; animating `height`, `top` or `margin` does. [E] Source: web.dev LCP/CLS docs.
- **Animation JS budgets:** 0KB for small-business sites (CSS only). ≤15KB gz for store or lead-gen sites with specific needs. ≤60KB gz for a brand site's storytelling route only. [C]

## 4. Modern platform feature table (status as of December 8, 2026)

Browser support moves monthly. Re-check any "not Baseline" row on MDN or web.dev before relying on it.

| Feature | Solves | Status | Policy | Fallback | Replaces |
|---|---|---|---|---|---|
| `<dialog>` | Accessible modals, top layer | Baseline (2022) | Use now | — | Micromodal |
| Popover API | Light-dismiss overlays | Baseline Jan 27, 2025 | Use now | — | Dropdown JS |
| Invoker commands | No-JS dialog/popover control | Baseline Dec 12, 2025 | Use now | Click handler | Boilerplate JS |
| Anchor positioning | Tethered, flipping tooltips/menus | Baseline Jan 13, 2026 | Use now with `@supports` | Static position | Popper / Floating UI |
| Same-document view transitions | Animated state changes | Baseline Oct 14, 2025 | Use now | Instant update | FLIP libraries |
| Cross-document view transitions | MPA page transitions | Chrome 126+, Safari 18.2+; **no Firefox** | Progressive enhancement | Normal navigation | Barba.js, Swup |
| Scroll-driven animations | Off-main-thread scroll effects | Baseline Oct 27, 2026 | Use now, reduced-motion-gated | Static | AOS, simple ScrollTrigger |
| `@starting-style` + `allow-discrete` | Enter/exit from `display:none` | Baseline 2024 | Use now; verify Firefox | Instant | Class-toggling JS |
| `linear()` easing | Springs in CSS | Baseline late 2023 | Use now | cubic-bezier | Simple spring JS |
| `<details name>` + `::details-content` | No-JS accordion | Baseline 2024 / late 2025 | Use now | — | Accordion JS |
| `interpolate-size` / `calc-size()` | Animate to `height:auto` | **Chromium only**; Safari TP | Progressive enhancement | Grid `0fr→1fr` | Height-measuring JS |
| Customizable `<select>` | Styleable native select | Chrome 135, Safari 27; **no Firefox** | Enhancement in `@supports` | Classic select | Select2, Choices.js |
| Container size / style queries | Component responsiveness, variants | Baseline 2023 / May 2026 (custom props) | Use now | Classes | ResizeObserver |
| Scroll-state queries | Stuck/snapped styling | Chromium only (133+) | Wait | IntersectionObserver | Sticky JS |
| CSS carousels | No-JS carousel controls | Chromium only (135+) | Wait | Buttons + `scrollBy` | Swiper (partly) |
| `:has()`, nesting, subgrid | Parent-state styling, authoring | Baseline 2023 | Use now | — | JS classes, Sass |
| Speculation Rules | Near-instant MPA navigation | **Chromium only** | Use now, `eagerness: moderate` | Normal nav | instant.page |
| `content-visibility: auto` | Skip offscreen rendering | Baseline 2025 | Long pages | — | — |
| `scrollend` | Post-scroll logic | Baseline Dec 2025 | Use now | Debounce | — |
| `text-wrap: balance` / `pretty` | Headline wrapping | balance Baseline 2024; pretty **not Firefox** | balance now | Normal wrap | Balance-text JS |
| `field-sizing: content` | Auto-growing inputs | Baseline Jun 16, 2026 | Use now | Fixed rows | Autosize JS |
| `light-dark()` | Theme tokens | Baseline 2024 | Use now | Media queries | — |
| `scheduler.yield()` | Break long tasks | Chrome 129, FF 142; **no Safari** | With fallback | `setTimeout(0)` | — |

**When a JS animation library is still justified.** Use GSAP for multi-element timelines, pinning, SVG morphing or SplitText. It has been free, plugins included, for commercial use since GSAP 3.13 (April 30, 2025), under Webflow's proprietary "No Charge" license, which bars only building a competing no-code animation tool. Use Motion (MIT) for gesture and spring UI in React islands. Avoid Lenis or other smooth-scroll libraries on client sites: they override native scroll physics and fight reduced-motion and assistive tech. Native CSS covers everything in §2 and `components.md`.

## 10. Open questions and caveats

- **Cross-document view transitions in Firefox:** Interop 2026 focus, no ship date. Re-check monthly.
- **`interpolate-size`:** one blog claims Firefox 138 and Safari 26 support, which contradicts MDN, caniuse and WebKit's Technology Preview 254 notes. Follow the latter (Chromium-only).
- **Anchor positioning:** one source dates Baseline to September 2026; web-features and web.dev say January 13, 2026, with some sub-features refined later.
- **Carbon v12 retune and Fluent easing discrepancies:** pin to the package versions you install.
- **Toast, hover-intent, stagger and sticky-bar values** are convention [C]; no controlled studies were found.
- **Big-site field performance:** not measured here. Use the CrUX API before benchmarking claims.
- **EAA for US microenterprises:** exempt for services per the directive text; confirm with counsel near the thresholds.
- **Focus ring (decided 2026-12-08):** the house default is 2px + 2px offset + a two-color halo, not GOV.UK's 3px yellow ring. It meets 2.4.13 AAA on any background without fighting brand palettes. A client may choose the GOV.UK style; record it.
