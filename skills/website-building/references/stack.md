<!-- Split from the research "Professional Website Standards for a Claude Code Skill" (checked 2026-12-07). Numbers in [brackets] are sources in sources.md. -->

# Recommended Stack

**Business sites: Astro (static output) + Tailwind or plain CSS with design tokens + a Git-based CMS + a CDN host (Cloudflare Pages or Netlify).**
- **Real-world performance:** In the HTTP Archive Technology Report (September 2026, mobile), 71.1% of 47,277 Astro origins passed all three Core Web Vitals, versus 35.7% of Next.js origins and 48.3% of WordPress origins (2.66M origins). Hosted builders also score well (Wix 80.9%, Squarespace 71.0%, Webflow 71.3%), which shows that the main driver is shipping little JavaScript, not the brand of tool.\[1\]\[77\]\[78\] October 2026 data is consistent (Astro 72.2%, Next.js 37.3%). These are population comparisons, not controlled experiments.\[79\]\[80\]
- **Stability:** Cloudflare acquired The Astro Technology Company on January 16, 2026; Astro stays MIT-licensed and deployable to any host.\[80\]\[81\]\[82\]\[83\]
- **AI-agent fit:** Astro output is mostly HTML and CSS in `.astro` files with content in Markdown/MDX collections, which keeps the code an agent writes small and easy to review. Fewer client-side state bugs, fewer hydration issues. [C, judgment]
- **SEO defaults:** static HTML, official sitemap integration, full control over head tags.
- **Why not Next.js by default:** it is the right tool for apps with logins and live data; for brochure and lead-gen sites it ships more JavaScript and passes CWV about half as often in field data.\[78\]\[79\]
- **Why not WordPress by default:** fine for clients who demand it, but its median performance is lower, it needs ongoing plugin/core security patching, and it fits a code-first agent workflow poorly.
- **Client handoff:** keep content in Markdown collections and add a Git-backed visual editor (Keystatic, Decap, or TinaCMS) so the owner edits text and images without touching code; use a hosted headless CMS (e.g., Sanity) only when there are many editors or frequent content.

**Stores: Shopify (Basic plan, Online Store 2.0 theme customized in code).** Hosted checkout keeps you on SAQ A, the owner gets a familiar admin, and field performance is strong. Use a custom Astro storefront + Shopify Storefront API/Buy Button (or Stripe Checkout for under ~10 SKUs with no inventory complexity) when the brand experience justifies the build.

**Standard integrations**
- Analytics: privacy-first cookieless (Plausible, Fathom, or Cloudflare Web Analytics) plus Google Search Console; GA4 only when the client runs Google Ads. [C]
- Forms: a serverless function or form service (e.g., Netlify Forms, Formspree, a Cloudflare Worker) + Turnstile + email notification. [C]
- Email capture: the client's ESP (Mailchimp, Kit, or Shopify Email for stores) with double opt-in. [C]
- Booking: Cal.com or Calendly embed. [C]
- Monitoring: uptime checks + Search Console + CrUX/PageSpeed Insights. [C]

**Ongoing client cost (indicative; verify at quote time)**
- Astro business site: domain (~$10–20/yr) + CDN hosting (often $0 on free tiers for small traffic) + forms/analytics (~$0–20/mo) + your maintenance retainer.
- Shopify store: $29–39/mo + 2.9% + 30¢ per card sale + paid apps (frequently $0–50/mo) + domain.\[67\]
- WordPress (if required): managed hosting (~$15–40/mo) + premium plugins + mandatory update retainer.
