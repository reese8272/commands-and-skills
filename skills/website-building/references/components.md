<!-- Split from the research "Interaction Layer Standards for Client Websites" (checked 2026-12-08).
     Read with interaction.md, which holds the tokens, timing and motion rules these specs use. -->

# Component interaction specs

Build each component on the native element named here; the platform status of each feature is in
`interaction.md` §4.

**Navigation / mega menu**
- Open on click; hover-to-open is an optional desktop enhancement only.
- Hover intent: about 100–150ms open delay and 300–500ms close delay, plus a "safe triangle" for diagonal movement.
- Close on Escape, outside click and focus-out.
- Mobile: a `100dvh` drawer.
- Keyboard: disclosure buttons with `aria-expanded`, not `role="menu"` (the APG reserves it for app menus).
- Mistakes: hover-only opening; no close delay; a top-level item that is both link and toggle.

**Modal / dialog**
- Use `<dialog>` via `showModal()` or `<button commandfor="d" command="show-modal">`. Invoker commands have been Baseline since December 12, 2025 (Chrome 135, Firefox 144, Safari 26.2).
- Focus the heading or first control on open. Background is inert natively. Return focus to the trigger on close. Escape closes.
- `closedby="any"` (Chrome 134, Firefox 141, Safari only in the 27.3 beta) needs a JS fallback for backdrop-close.
- Scroll lock: `body:has(dialog[open]) { overflow: hidden; }`.
- Motion: enter 200–300ms (opacity plus 8–16px translate); exit 150–200ms, using `@starting-style` and `transition-behavior: allow-discrete` (Baseline 2024).
- Don't use a modal for content users must compare with the page, for entry interstitials, or for flows over 2 steps.

**Popover / menu button**
- `popover="auto"` gives light-dismiss, Escape and top-layer placement (Baseline January 2025).
- Position with CSS anchor positioning and `position-try-fallbacks: flip-block`, Baseline January 13, 2026 with Firefox 147.
- Use `@supports (anchor-name: --x)` with a static-position fallback.

**Tooltip**
- Supplementary only.
- Show after 300–500ms hover or immediately on focus; hide after 100–200ms.
- Must meet WCAG 1.4.13: dismissible with Escape, hoverable, and persistent.
- On touch, use a toggletip (a button that opens a popover).
- `popover="hint"` ships in Chrome and Firefox but Safari only has it in the 27.3 beta, so treat it as an enhancement.

**Accordion**
- Use `<details>/<summary>`; exclusive accordions use a shared `name` (Baseline 2024).
- Animate with `::details-content` plus `interpolate-size: allow-keywords`. That is **Chromium-only** (129+), in Safari Technology Preview 254 (October 2026) and not in Firefox. Use a `grid-template-rows: 0fr→1fr` transition as the cross-browser alternative.
- Duration 200–250ms.
- Mistakes: `max-height: 9999px` hacks; exclusive mode on FAQs where users compare answers.

**Tabs**
- `role="tablist"/"tab"/"tabpanel"`. Arrows and Home/End move between tabs, with one tab stop.
- Use manual activation unless panels render instantly (APG).
- Use tabs for 2–6 peer panels; switch to an accordion on narrow screens.
- Don't hide critical info in non-default tabs.

**Carousel**
- Default to none. As Jakob Nielsen put it (NN/g, 2013): "It's just plain annoying for users to lose control of the user interface when things move around of their own accord."
- If one is used:
  - No autoplay, or pause on hover, focus and reduced motion with a visible pause button (WCAG 2.2.2).
  - Previous/next buttons ≥44px and dot buttons labeled "Slide 2 of 5."
  - The APG carousel pattern.
  - Swipe plus buttons (2.5.7).
  - `scroll-snap-type: x mandatory`.
- `::scroll-button()`/`::scroll-marker` are Chromium-only (135+), so wait.

**Gallery / lightbox / zoom**
- Thumbnails are buttons. The main image opens a `<dialog>` lightbox with arrows, swipe, Escape and pinch.
- Hover-zoom is desktop-only, with tap-to-zoom on touch.
- No entrance animation on the main (LCP) image.

**Forms**
- Validation ("reward early, punish late"): validate on blur the first time, then re-validate on input once a field is in error. [C, widely adopted; Baymard supports inline validation]
- Masks: no hard masks. Format leniently and accept paste.
- Never block paste in password fields (WCAG 3.3.8 AA).
- Passwords: show/hide toggle with `aria-pressed`; no confirm field.
- Choosing a control: radio buttons for 2–5 options, a segmented control for 2–3 view options, `<select>` for 6–15, and a filtering combobox for more.
- Customizable `<select>` (`appearance: base-select`) ships in Chrome 135+ and Safari 27 (September 2026) but **not Firefox**. Use it only inside `@supports`.
- Multi-step: "Step 2 of 4" with labels, ≤5 steps, data kept on Back.
- Dates: native `type="date"` for known dates (three text fields for birthdays, per GOV.UK). Use a custom calendar only for availability, with APG grid keys.
- File upload: native input plus a drop zone, showing name, size, progress and a remove button.

**Search / autocomplete**
- Debounce 150–300ms, start after 1–2 characters, show a maximum of 8–10 suggestions.
- Follow the APG combobox pattern (arrows, Enter, Escape, `aria-activedescendant`).
- No-results pages offer spelling fixes, categories and contact (Baymard).

**Filters**
- Desktop: apply instantly with a result count and removable chips, keeping each change within INP.
- Mobile: a full-screen drawer with a batch "Show 124 results" button (Baymard).
- Keep filter state in the URL.

**Whole-card links**
- One `<a>` on the title, with `::after { position:absolute; inset:0 }` to cover the card.
- Raise secondary controls with `position: relative; z-index: 1`.
- Hover lift ≤2px or a shadow step at 150ms.
- Never wrap buttons inside an `<a>`.

**Consent banners**
- Non-modal bottom banner. Put "Accept all" and "Reject all" at equal size, weight and contrast, plus "Customize."
- No pre-checked categories. Honor Global Privacy Control.
- California's CCPA regulations (§7004) require symmetry in choice and ban manipulative design. GDPR/ePrivacy require refusal to be as easy as consent.

**Add-to-cart / mini-cart / quantity**
- On add:
  1. "Adding…" label within 100ms.
  2. Count update with a 150ms scale.
  3. A 300ms drawer or inline confirmation with "View cart / Checkout."
  4. `role="status"` announcement.
- Quantity: ≥44px −/+ buttons and a numeric input; debounce cart updates 300–500ms.

**Video / audio**
- Never autoplay audio.
- Background video:
  - ≤5s loops or a pause button (2.2.2).
  - `playsinline muted loop preload="none"`.
  - Poster image as the LCP candidate.
  - Skip under reduced motion or Save-Data.
  - Keep files ≤2–4MB.
- Content video: captions (1.2.2) and no autoplay.

**Theme toggle**
- Default to `prefers-color-scheme`, set `color-scheme: light dark`, and use `light-dark()` (Baseline 2024).
- Persist the choice in `localStorage` and apply it from a blocking inline `<head>` script to avoid a flash.
- Three-state control: System/Light/Dark.
- The core rule still applies: ship dark mode only if it is fully designed and contrast-tested.

# Type-specific interaction additions

- **Store:**
  - "Load more" with Back restoration.
  - A batch-apply mobile filter drawer.
  - The add-to-cart sequence.
  - PDP lightbox with swipe and pinch.
  - Variant swatches as radio groups with text labels, unavailable variants marked, not hidden.
  - A sticky mobile ATC bar after the main ATC scrolls out of view.
  - On Shopify, check whether the theme defaults to infinite scroll (e.g., Horizon auto-load) and switch to "Load more."
- **Lead-gen / service:**
  - Multi-step form with progress.
  - `tel:` links in the mobile header.
  - Inline success with focus moved to it.
  - No exit-intent modals on mobile.
- **Booking:**
  - APG grid calendar with unavailable dates announced; slots as radio buttons.
  - Hold timers only if real, with an option to extend (WCAG 2.2.1).
  - No optimistic confirmation.
  - Explicit timezone.
- **Portfolio:**
  - Lightbox galleries.
  - Grid-to-detail view transitions (the best use of shared-element transitions).
  - Hover previews only under `(hover:hover)`.
  - Video loops with pause controls.
