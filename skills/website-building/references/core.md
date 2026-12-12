<!-- Split from the research "Professional Website Standards for a Claude Code Skill" (checked 2026-12-07). Numbers in [brackets] are sources in sources.md. -->

# Universal core (every site)

Labels: **[E]** = standard or published research, follow without exception. **[C]** = professional convention, a default you may override with a stated reason.

### 1. Visual design

**Typography**
- Set body text at 16–18px on all viewports; never below 16px for paragraph text. [C]
- Set body line-height to 1.5–1.7 (unitless). Ensure layouts survive WCAG 1.4.12 Text Spacing overrides (line height 1.5×, paragraph spacing 2×, letter spacing 0.12×, word spacing 0.16×) without clipping. [E: WCAG 2.2 SC 1.4.12]
- Cap body line length at 50–75 characters (use `max-width: 65ch` as default); never exceed 80 characters. Baymard's readability research puts the optimum at 50–75 characters, and WCAG SC 1.4.8 (AAA) sets 80 as the ceiling. On phones, 30–50 characters is acceptable. [E: Baymard; WCAG 1.4.8]\[4\]\[5\]\[6\]
- Use a modular type scale with ratio 1.2–1.333 and no more than 6 sizes site-wide (e.g., 16/20/25/31/39/49). [C]
- Use at most 2 typefaces (one display, one text) and at most 3 weights in total (e.g., 400, 600, 700). [C]
- Left-align body text; never justify body text; center-align only lines of 3 or fewer. [C]
- Write headings in sentence case; reserve all-caps for labels of 3 words or fewer with letter-spacing ≥ 0.05em. [C]

**Spacing and layout**
- Use a 4px base with an 8px spacing scale (4, 8, 12, 16, 24, 32, 48, 64, 96, 128); no arbitrary values. [C]
- Use a 12-column grid on desktop, 4 columns on mobile, max content width 1200–1280px, with 16–24px side gutters on mobile. [C]
- Separate major homepage sections with 64–128px vertical padding on desktop and 48–80px on mobile; keep that rhythm consistent across the page. [C]
- Put more space between groups than within groups (proximity), so related items visibly cluster. [C]

**Color**
- Meet text contrast of at least 4.5:1, or 3:1 for large text (≥ 24px regular or ≥ 18.66px bold). [E: WCAG 2.2 SC 1.4.3]
- Meet 3:1 contrast for UI component boundaries, focus indicators, and meaningful icons/graphics. [E: WCAG 2.2 SC 1.4.11]
- Never convey information by color alone (error states need an icon or text too). [E: WCAG 2.2 SC 1.4.1]
- Use one brand/accent color plus neutrals plus semantic colors (success/warning/error); reserve the accent for primary actions and key highlights. [C]
- Check every color pair with a contrast tool before shipping; low-contrast text is the #1 detected failure, on 83.9% of top home pages. [E: WebAIM Million 2026]\[7\]\[8\]
- Ship dark mode only if it is fully designed and contrast-tested; otherwise ship light only. A half-finished dark mode is worse than none. [C]

**Visual hierarchy**
- Give each page exactly one dominant focal point above the fold (headline + primary CTA). [C]
- Write descriptive headings every 2–4 paragraphs so users can scan in the layer-cake pattern, which NN/g found to be the most effective scanning pattern after reading every word. [E: NN/g eyetracking]\[2\]
- Front-load headings, links, and bullets with the information-carrying words. [E: NN/g F-pattern research]

**Imagery**
- Use real photos of the business, people, work, and products; use stock photos only for abstract backgrounds, never to depict "the team" or "customers." [C]
- Lock aspect ratios per role (e.g., hero 16:9 or 3:2, cards 4:3 or 1:1, portraits 4:5) and set explicit `width`/`height` or `aspect-ratio` on every image to prevent layout shift. [E: web.dev CLS guidance]
- Use one icon set at a consistent stroke width and size; never use emoji as UI icons. [C]
- Use illustration only when it is commissioned or brand-specific; generic AI or stock illustration signals "template." [C]

**Motion**
- Keep UI transitions at 150–300ms; never animate content into view in a way that delays reading or the LCP element. [C; LCP part E: web.dev]
- Honor `prefers-reduced-motion: reduce` by disabling non-essential animation. [E: WCAG 2.2 SC 2.3.3 (AAA) technique; [C] as universal default]
- Never autoplay carousels; any auto-moving content lasting > 5 seconds needs pause/stop/hide controls. [E: WCAG 2.2 SC 2.2.2]
- Nothing flashes more than 3 times per second. [E: WCAG 2.2 SC 2.3.1]

### 2. Structure and content

**Universal page set**
- Every site has: Home, About, Contact, Privacy Policy, Accessibility Statement, and a 404 page. Add Terms when the site sells, collects accounts, or offers downloadable/user content. [C; privacy E where state law applies]

**Homepage anatomy (default order)**
1. Header: logo (links home), ≤ 7 primary nav items, one primary CTA button, phone number for local businesses.
2. Hero: a headline stating what you do and for whom (≤ 10 words), a one-sentence subhead with the outcome, a primary CTA, and a real image.
3. Proof strip: review rating, client logos, or credentials immediately below the hero.
4. Offer: services or product categories (3–6 items), each linking to its own page.
5. How it works / process: 3–4 steps.
6. Detailed proof: 2–3 named testimonials with photo, role, and specifics; or case studies.
7. Differentiators / guarantee.
8. FAQ: 4–8 real objections answered in plain language.
9. Final CTA band repeating the primary action.
10. Footer: NAP (name, address, phone), hours, service area, secondary nav, legal links, social links. [C overall]

**Navigation, header, footer**
- Keep top-level navigation to 7 or fewer items with plain labels ("Services," not "Solutions"). [C]
- Keep navigation, help/contact links, and footer in the same relative order on every page. [E: WCAG 2.2 SC 3.2.3; SC 3.2.6 Consistent Help]
- Use a visible, labeled menu button on mobile; place the primary CTA outside the hamburger. [C]
- Provide a "Skip to main content" link as the first focusable element. [E: WCAG 2.2 SC 2.4.1]

**Copywriting**
- Write the H1 as a specific value proposition naming the customer and the outcome; ban generic verbs ("elevate," "unlock," "supercharge," "seamless"). [C]
- Write CTA labels as verb + object ("Get a free quote," "Book a call," "Shop the collection"); never "Submit," "Learn more," or "Click here" alone. [C; link-purpose part E: WCAG SC 2.4.4]
- Use second person ("you") and short sentences; aim for a reading level around grade 8. [C]
- Every number or claim on the page must be verifiable (no invented stats, ratings, or client counts). [C; also FTC truth-in-advertising]

**Trust signals**
- Show real contact details on every page: a phone number and/or email address, plus a physical address for local businesses. [C]
- Use testimonials with full name (or first name + last initial), photo or company, and a specific result; never fabricated or AI-written reviews. [C; FTC rule on fake reviews]
- Show credentials, licenses, insurance, and association memberships near the CTA they support. [C]

### 3. Conversion and UX

- Place the primary CTA in the hero, after each major proof section, and in a final CTA band; use one primary action per page and style secondary actions differently. [C]
- Make interactive targets at least 24×24 CSS px (or properly spaced); use 44×44px as the house default for primary controls. [E: WCAG 2.2 SC 2.5.8 AA = 24px; SC 2.5.5 AAA = 44px]\[9\]\[10\]\[11\]
- Label every form field with a visible `<label>`; never use placeholder text as the only label. Missing labels appear on 51% of top home pages. [E: WCAG SC 1.3.1/3.3.2; WebAIM Million 2026]\[12\]
- Collect only the fields you need; contact/lead forms default to 3–5 fields (name, email or phone, message, optional service). [C, consistent with Baymard's finding that field count matters more than step count]
- Use correct `type` and `autocomplete` attributes on every personal-data field (email, tel, name, address). [E: WCAG 2.2 SC 1.3.5]
- Validate inline after a field loses focus, show errors as text next to the field, and summarize errors at the top on submit; never clear valid input after an error. [E: WCAG SC 3.3.1, 3.3.3; Baymard]
- Never require users to re-enter information already provided in the same process. [E: WCAG 2.2 SC 3.3.7]
- Never use cognitive tests (puzzles, transcription CAPTCHAs) for login or forms without an alternative; prefer invisible bot protection. [E: WCAG 2.2 SC 3.3.8]
- Show a clear success state after submit (what happens next and when). [C]
- Design mobile-first: layouts must work at 320px wide without horizontal scrolling. [E: WCAG SC 1.4.10 Reflow]
- Keep sticky headers from covering focused elements. [E: WCAG 2.2 SC 2.4.11]

### 4. Accessibility

- Target **WCAG 2.2 Level AA** for every site. WCAG 2.2 is the current W3C Recommendation (published October 5, 2023, updated December 12, 2024, and approved as ISO/IEC 40500:2025); WCAG 3 remains a Working Draft (latest September 2026) and W3C says the best way to prepare is to meet WCAG 2.2 now. [E: W3C]\[13\]\[14\]\[15\]\[16\]
- Fix the "big six" first: low contrast (83.9% of home pages), missing alt text (53.1%), missing form labels (51.0%), empty links (46.3%), empty buttons (30.6%), missing `lang` attribute (13.5%). These six account for 96% of detected errors. [E: WebAIM Million 2026]\[12\]\[17\]\[18\]
- Give every meaningful image descriptive `alt`; give decorative images `alt=""`. [E: WCAG SC 1.1.1]
- Give every icon-only link/button an accessible name. [E: WCAG SC 4.1.2, 2.4.4]
- Set `<html lang="en">`. [E: WCAG SC 3.1.1]
- Use one H1 per page and never skip heading levels. [C, supports WCAG SC 1.3.1]
- Make every function keyboard-operable with a visible focus indicator. [E: WCAG SC 2.1.1, 2.4.7]
- Prefer native HTML elements over ARIA; pages with ARIA averaged 59.1 errors versus 42 without. [E: WebAIM Million 2026]\[8\]\[12\]
- Never install an accessibility overlay widget; UsableNet counted 1,416 sued businesses that already had a widget installed in 2025. [E: UsableNet 2025 year-end report]\[19\]\[20\]
- Publish an accessibility statement with a contact method for reporting barriers. [C]
- Combine automated testing (axe/Lighthouse) with a manual keyboard pass and a screen-reader pass; automated tools catch only a subset of failures. [E: WebAIM]\[17\]

**Legal exposure (US).** ADA Title III has no small-business exemption. Seyfarth Shaw counted 3,117 federal website accessibility lawsuits in 2025 (up 27% from 2,452 in 2024); UsableNet counted 5,114 across federal plus New York and California state courts, and found 64% of defendants had under $25M in annual revenue.\[19\]\[21\]\[22\] Federal law has no Title III website regulation, so courts use WCAG 2.x AA as the de facto benchmark; DOJ's Title II rule (state and local governments) references WCAG 2.1 AA. Building to 2.2 AA covers both.

### 5. Performance

- Pass Core Web Vitals at the 75th percentile of real users: **LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1** (poor: LCP > 4.0 s, INP > 500 ms, CLS > 0.25). Thresholds are unchanged as of December 2026; INP replaced FID in March 2024. [E: web.dev / Google]\[23\]\[24\]\[25\]\[26\]
- Set a per-page budget for a small business site: ≤ 1 MB total transfer on the homepage, ≤ 150 KB compressed JavaScript, ≤ 100 KB fonts, LCP image ≤ 200 KB. For context, the 2025 Web Almanac (July 2025 crawl) puts the median home page at 2,559 KB on mobile and 2,862 KB on desktop, and found that 57% of mobile home pages under 1 MB passed Core Web Vitals versus 30% of those 5 MB or larger. [Budget C; median E: HTTP Archive]
- Serve images as AVIF or WebP with responsive `srcset`/`sizes`; never serve an image wider than 2× its rendered size. [C, consistent with web.dev]
- Put `fetchpriority="high"` on the LCP image and never `loading="lazy"` on it; lazy-load below-the-fold images only. [E: Chrome Modern Web Guidance]\[27\]\[28\]
- Render the LCP image as an `<img>` in the initial HTML, not a CSS background or JS-injected element. [E: web.dev/Chrome guidance]\[28\]\[29\]
- Self-host fonts as WOFF2, subset them, load only used weights, preload the one above-the-fold font file, and use `font-display: swap` with a metric-matched fallback. [E/C: web.dev; corewebvitals.io]\[28\]
- Defer or remove third-party scripts; every tag (chat widget, pixel, heatmap) needs a stated business justification. [C]
- Use static generation or server rendering; never client-side-render marketing content. [E: Chrome/web.dev LCP guidance]\[30\]

### 6. SEO and discoverability

- Give every page a unique `<title>` (≤ 60 characters, primary keyword + brand) and a unique meta description (≤ 155 characters). [C, Google Search Central fundamentals]
- Set a self-referencing `rel="canonical"` on every indexable page; one URL per piece of content. [E: Google Search Central]
- Generate `sitemap.xml` automatically, reference it in `robots.txt`, and submit it in Search Console. [E: Google Search Central]
- Use clean, lowercase, hyphenated URLs that describe the page. [C]
- Add Open Graph and Twitter card tags with a 1200×630 image. [C]
- Use JSON-LD for structured data and ensure it matches visible content. [E: Google]
- Add `Organization` (or `LocalBusiness`) and `WebSite` schema sitewide; add `BreadcrumbList` on deep pages. [E/C: Google]
- Do not chase deprecated rich results: Google phased out seven structured data features in 2025 (Book Actions, Course Info, ClaimReview, Estimated Salary, Learning Video, Special Announcement, Vehicle Listing), and FAQ rich results are no longer a general SERP feature. FAQ markup is harmless but should not be expected to produce a rich result. [E: Google Search Central blog, June 12, 2025]\[31\]\[32\]\[33\]\[34\]
- **AI search:** Google's guide "Optimizing your website for generative AI features on Google Search" (published May 15, 2026; consolidated December 2, 2026) states there are no additional requirements or special optimizations to appear in AI Overviews or AI Mode beyond SEO fundamentals: be crawlable, indexed, and snippet-eligible. Do not build `llms.txt` files or AI-only pages for Google. [E: Google Search Central]\[35\]\[36\]\[37\]\[38\]
- Verify the site in Search Console, and leave the generative AI features toggle on unless the client opts out (opting out removes AI Overviews/AI Mode traffic). [E: Google]\[39\]\[40\]
- Write answer-first content: state the direct answer in the first 1–2 sentences under each heading, then elaborate. This serves both scanning users and answer engines. [C]

### 7. Legal, privacy, security (universal part)

- Publish a privacy policy on every site that collects any personal data (contact forms, analytics, email capture); California's CalOPPA requires a posted policy for any commercial site collecting PII from Californians, regardless of size. [E: CalOPPA]
- Use cookieless or privacy-first analytics by default so no consent banner is needed for US-only audiences; add a consent banner only when using ad pixels or serving EU/UK visitors. [C]
- Know when state privacy laws apply: most comprehensive state laws apply at 100,000 state residents' data per year; Rhode Island and Connecticut apply at 35,000; Delaware drops to 10,000 on January 1, 2027; Texas and Nebraska have no volume threshold but exempt SBA-defined small businesses (except for selling sensitive data). Most of your small clients fall below these thresholds, but stores with national reach should check annually. [E: state statutes as compiled by privacy trackers]\[41\]\[42\]\[43\]\[44\]\[45\]\[46\]\[47\]
- Apply GDPR only when the business offers goods/services to people in the EU or monitors their behavior (GDPR Art. 3(2)); a US-only local business generally is not in scope. [E: GDPR]
- Serve every page over HTTPS with HSTS (`max-age` ≥ 31536000). [C, OWASP]
- Set security headers: `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy`, and `frame-ancestors 'none'` (or `X-Frame-Options: DENY`). [C, OWASP Secure Headers]
- Protect every form with server-side validation, a honeypot field, rate limiting, and an invisible challenge (e.g., Cloudflare Turnstile); never a visual CAPTCHA puzzle. [C; puzzle ban E: WCAG 3.3.8]
- Pin dependencies with a lockfile, enable automated dependency updates (Dependabot/Renovate), and run `npm audit` in CI. [C]
