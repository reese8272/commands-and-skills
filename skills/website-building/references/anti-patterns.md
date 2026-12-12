<!-- Split from the research "Professional Website Standards for a Claude Code Skill" (checked 2026-12-07). Numbers in [brackets] are sources in sources.md. -->

# Anti-Patterns (and Fixes)

Anthropic's own frontend-design guidance calls the root cause "distributional convergence": without direction, models sample the most common choices, and an unguided landing page "almost always" gets Inter, purple gradients on white, and minimal animation.\[70\]\[71\] The fix is giving the agent explicit design decisions (hex values, named typefaces, layout patterns) instead of adjectives.\[70\]

| Anti-pattern | Why it reads as amateur/AI | Fix |
|---|---|---|
| Purple/indigo-to-blue gradient hero, gradient headline text | The default of Tailwind's `indigo-500` era and AI builders\[72\]\[73\] | Derive palette from the client's brand; max one gradient per page, never on text |
| Inter (or Geist) for every element | Default safe sans\[70\]\[74\] | Pick a display + text pairing per project from a curated list; record it in a DESIGN.md |
| Centered hero + three identical icon cards + pill badge | Template median layout\[75\]\[76\] | Vary section layouts; use asymmetric or image-led heroes; tie each section to a specific job |
| Emoji or the default Lucide sparkle as icons | Generic, unbranded\[76\] | One consistent icon set, custom where it matters |
| Glassmorphism, blobs, glow shadows everywhere | Decoration without purpose | Flat surfaces, one shadow scale, borders over glows |
| "Elevate / Unlock / Seamless / Supercharge" copy | Generated-copy tells\[75\]\[76\] | Specific nouns and numbers about this client |
| Round unverifiable stats ("10,000+ happy customers") | Invented proof\[75\] | Only real, sourced numbers; otherwise omit |
| Stock "handshake" or AI-generated people | Signals no real business | Real photos of owner, team, work; commission a 2-hour shoot |
| Animations on every element, scroll-jacking | Slows reading, hurts LCP/INP | Motion only for state change and feedback, 150–300ms |
| Lorem ipsum, "Your Company," placeholder links, `href="#"` | Unfinished | Pre-launch link check; content inventory sign-off |
| Inconsistent radius, spacing, and fonts across pages | No design system | Tokens file for color, spacing, radius, and type; lint against it |
| Low-contrast gray text on white | #1 accessibility failure | Body text at ≥ 4.5:1; test every pair |
| Auto-playing carousel hero | Ignored by users, accessibility issue | Single static hero with one message |
| Accessibility overlay widget | Doesn't prevent lawsuits | Fix the code |
| Pop-up on page load | Interrupts first task | Exit-intent or post-scroll at most, easy to dismiss |
| Footer without address/phone, © year out of date | Looks abandoned | Dynamic year; full NAP |

## Interaction anti-patterns (from the interaction research, checked 2026-12-08)

| Anti-pattern | Fix |
|---|---|
| Hover-only content or menus | Click/tap to open; hover as enhancement under `(hover:hover)` |
| `outline: none` with no replacement | `:focus-visible` 2px ring + 2px offset, ≥3:1 |
| Missing pressed/loading states | `:active` within 100ms; loading label + live region |
| Disabled submit until valid | Enabled submit + error summary |
| Fade-in-everything on scroll | No reveals above the fold or on LCP; once-only, ≤24px |
| Scroll-jacking / smooth-scroll libraries | Native scroll; scroll-driven CSS that preserves speed |
| Animating height/top/width | transform/opacity; grid `0fr→1fr` |
| `transition: all` | List properties explicitly |
| Same enter/exit duration, linear easing | Exit ≈70% of enter; decelerate in, accelerate out |
| Toasts for errors | Inline errors + error summary |
| Spinner flash on fast loads | Delay loader 300–500ms |
| Infinite scroll on PLPs | "Load more" + Back restoration |
| `role="menu"` on site nav | Disclosure buttons |
| Autoplay carousel | Static hero or manual carousel with pause |
| Drag-only sliders | Add buttons/inputs (2.5.7) |
| `user-scalable=no` | Remove |
| Sticky header covering anchors/focus | `scroll-padding-top` |
| Asymmetric consent, pre-checked boxes, confirmshaming, fake countdowns, hidden fees, hard cancel | Equal choices; unchecked; neutral copy; real deadlines; all-in pricing; cancel as easily as signup (FTC Section 5/ROSCA, CCPA §7004, EU DSA Art. 25) |
