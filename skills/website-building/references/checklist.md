<!-- Split from the research "Professional Website Standards for a Claude Code Skill" (checked 2026-12-07). Numbers in [brackets] are sources in sources.md. -->

# Checklists

## Pre-Launch Checklist (pass/fail)

**Accessibility**
- [ ] axe/Lighthouse report 0 violations on every template
- [ ] All text ≥ 4.5:1 (large ≥ 3:1); UI components and focus ≥ 3:1
- [ ] Every image has appropriate alt; every link/button has an accessible name
- [ ] `<html lang>` set; one H1 per page; no skipped heading levels
- [ ] Full keyboard pass: visible focus, no traps, skip link works, sticky header doesn't hide focus
- [ ] Targets ≥ 24×24px (primary controls 44×44px)
- [ ] All form fields have visible labels, `autocomplete`, and text error messages
- [ ] Layout works at 320px and at 200% zoom; text-spacing override doesn't clip
- [ ] `prefers-reduced-motion` respected; no auto-advancing carousel
- [ ] Screen-reader smoke test on homepage and primary conversion path
- [ ] Accessibility statement published; no overlay widget

**Performance**
- [ ] Lab (Lighthouse mobile): LCP ≤ 2.5 s, CLS ≤ 0.1, TBT ≤ 200 ms
- [ ] Homepage ≤ 1 MB transfer; JS ≤ 150 KB compressed
- [ ] LCP image has `fetchpriority="high"`, is not lazy, and is in initial HTML
- [ ] All images AVIF/WebP, responsive, with width/height
- [ ] Fonts self-hosted WOFF2, subset, `font-display: swap`
- [ ] Every third-party script justified and deferred

**SEO**
- [ ] Unique title (≤ 60 chars) and meta description (≤ 155 chars) on every page
- [ ] Canonical tags; no `noindex` left from staging
- [ ] `sitemap.xml` and `robots.txt` live; sitemap submitted in Search Console
- [ ] JSON-LD validates in Rich Results Test (Organization/LocalBusiness, Product, Breadcrumb as applicable)
- [ ] Open Graph image renders in a share preview
- [ ] 301 redirects from old URLs (redesigns); custom 404 page
- [ ] Google Business Profile complete and NAP matches site (local)

**Content and design**
- [ ] No placeholder text, `href="#"`, broken links, or lorem ipsum (link checker passes)
- [ ] All claims, stats, and testimonials verified by client
- [ ] Phone, email, and address correct and tappable
- [ ] Design tokens used; no off-scale spacing, colors, or font sizes
- [ ] Anti-pattern table checked; zero items present
- [ ] Favicon, Apple touch icon, and dynamic © year

**Conversion**
- [ ] Primary CTA visible above the fold on mobile and desktop
- [ ] Every form submits, sends notification, shows success state, and fires the analytics event
- [ ] Spam protection active (honeypot + Turnstile + server validation)

**Legal, privacy, security**
- [ ] Privacy policy matches actual data collection and tools
- [ ] Terms, returns, and shipping pages present (stores)
- [ ] Consent banner present if ad pixels or EU targeting; absent otherwise
- [ ] HTTPS everywhere; HSTS and security headers pass securityheaders.com at grade A
- [ ] Dependencies audited; lockfile committed; automated updates on
- [ ] Store: checkout hosted; SAQ A script-attack confirmation obtained from provider

**Store-specific**
- [ ] Every product: ≥ 3 images incl. in-scale; price; variants; stock state
- [ ] Shipping cost/delivery estimate and returns link on PDP
- [ ] Guest checkout prominent; test orders placed with card and wallet; refund tested
- [ ] Product schema validates; tax and shipping zones configured

**Interaction** (from the interaction research, checked 2026-12-08)
- [ ] Tab through every page: every control shows a 2px+ ring, the order is logical, and nothing is hidden under sticky UI *(manual, or `chrome-devtools` Tab presses with screenshots)*
- [ ] Every interactive element has hover, focus-visible, active and disabled styles *(a state sheet page listing every control)*
- [ ] Each component passes its APG key contract *(manual against the APG)*
- [ ] With OS reduced motion on, no translation, parallax, auto-advance or shimmer remains *(DevTools Rendering emulation)*
- [ ] No hover-dependent content *(real phone)*
- [ ] INP ≤ 200 ms on the slowest interaction at 4× CPU throttling *(DevTools + Web Vitals extension)*
- [ ] The LCP element is not animated, and CLS ≤ 0.1 during interactions *(Lighthouse)*
- [ ] Loaders appear only after 300 ms; double submit is impossible *(throttling, rapid clicks)*
- [ ] Live regions announce toasts, cart and form results *(VoiceOver/NVDA)*
- [ ] Back restores scroll; the page is bfcache-eligible *(DevTools Application bfcache test)*
- [ ] Pinch-zoom works and every drag has an alternative *(device)*
- [ ] Firefox pass: cross-document transitions and `@supports` fallbacks degrade cleanly *(manual)*
- [ ] Consent banner (if any) is symmetric and honors GPC *(GPC extension)*
- [ ] Mobile keyboard doesn't cover inputs or sticky bars; inputs use correct `type`/`autocomplete` *(device)*

**Handoff**
- [ ] Client can edit content via CMS (tested by the client)
- [ ] Accounts (domain, host, analytics, Search Console, GBP, Shopify) owned by the client
- [ ] Backup/rollback procedure documented

## After Launch: Monitoring and Maintenance

- Weekly: uptime alerts; form-delivery test (automated).
- Monthly: dependency updates and security advisories; Search Console coverage and Core Web Vitals report; broken-link scan.
- Quarterly: axe re-scan of all templates; content review of prices, hours, team, and testimonials; review of third-party scripts.
- Annually: re-check state privacy thresholds and update privacy policy; renew domain; review WCAG/CWV standards (WCAG 3 status, any CWV metric change); re-confirm SAQ A.
- After 28 days live: confirm field CWV pass in PageSpeed Insights/Search Console (CrUX needs real traffic, so small sites may lack field data; rely on lab plus RUM in that case).
