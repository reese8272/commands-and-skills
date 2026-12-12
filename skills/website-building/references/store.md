<!-- Split from the research "Professional Website Standards for a Claude Code Skill" (checked 2026-12-07). Numbers in [brackets] are sources in sources.md. -->

# Module A: Store (thick module)

**Page set:** Home, Shop/Collection (PLP), Product (PDP), Cart, Checkout (hosted), Order confirmation, Shipping, Returns/Refunds, Size guide (apparel), FAQ, Contact, About, Privacy, Terms, Accessibility.

**Product listing pages**
- Show image, name, price, and key variant info (e.g., color swatches) on every card; show at least one image per product in lists and preferably support a second on hover/swipe. [C; Baymard recommends ≥ 3 images per product]\[48\]\[49\]
- Provide sort and filter once a collection exceeds about 20 products. [C]

**Product detail pages**
- Show 3–5+ images per product (5–15 for apparel), including at least one in-scale image; 42% of users try to judge size from images, and 37% of benchmarked sites still lack an in-scale image. [E: Baymard]\[50\]\[51\]\[52\]\[53\]
- Show apparel and wearables on a human model. [E: Baymard]\[54\]\[55\]
- Show the return policy (or a direct link) and a shipping cost/delivery estimate near the Add-to-Cart button; 44% of sites fail to show returns on the product page while 60% of users look for it there. [E: Baymard]\[53\]\[55\]
- Use buttons (not dropdowns) for size selection, and disable unavailable variants visibly. [E: Baymard]\[55\]
- Add `Product` schema with `Offer` (price, currency, availability) and `AggregateRating` only for genuine on-site reviews. [E: Google Merchant/structured data docs]

**Cart and checkout**
- Show total cost including shipping and tax before checkout starts; 40% of US shoppers who abandoned a checkout chose "extra costs too high (shipping, tax, fees)," the top reason on Baymard's list (which excludes "just browsing" abandoners). [E: Baymard]
- Offer guest checkout and make it the most prominent option; Baymard lists "the site wanted me to create an account" at 18% of abandonments, and 44% of sites make guest checkout needlessly hard to find. [E: Baymard]
- Target about 8 checkout form fields (12–14 total form elements); the 2024 average was 11.3 fields across 5.1 steps. [E: Baymard checkout benchmark 2024]\[56\]\[57\]
- Use one address field line by default (hide Address Line 2 behind a link), merge name fields, and collapse coupon entry behind a link. [E: Baymard]\[58\]\[59\]
- Display delivery dates, not just shipping methods; Baymard lists "delivery was too slow" at 20% of abandonments. [E: Baymard]
- Expect baseline cart abandonment near 70%: Baymard's 70.22% is an unweighted average of 50 published studies from 2006 to 2025 (documented rates range from 55% to 84%), and 42% of US shoppers have abandoned a cart because they were just browsing or not ready to buy. Measure against this, not against zero. [E: Baymard]

**Payments**
- Offer cards plus Apple Pay, Google Pay, and PayPal (or Shop Pay on Shopify); express wallets cut form fields on mobile. [C]
- Never let card data touch your servers; use a hosted checkout (Shopify Checkout, Stripe Checkout) or the processor's iframe fields. [E: PCI DSS]
- Validate on SAQ A. Since the January 2025 revision (effective March 31/April 1, 2025), SAQ A drops requirements 6.4.3 and 11.6.1 but requires you to confirm your site "is not susceptible to attacks from scripts," either by implementing script controls yourself or by getting written confirmation from your PCI-compliant provider.\[60\]\[61\]\[62\]\[63\]\[64\] Redirecting to a fully hosted checkout is the simplest way to meet this. [E: PCI SSC]

**Store legal:** Publish Shipping, Returns/Refunds, and Terms of Sale pages linked from the footer and the PDP; Baymard flags missing footer links to returns and shipping info as a common failure. [E: Baymard]\[54\]

**Platform decision (store)**
- **Fully hosted (Shopify theme):** default for any client who will add products, manage inventory, or run sales without you. Shopify Basic is $39/month (or $29/month billed annually), with 2.9% + 30¢ per online card sale via Shopify Payments and a 2% surcharge if a third-party gateway is used.\[65\]\[66\]\[67\]\[68\] Shopify mobile origins passed Core Web Vitals at 76.2% (HTTP Archive Tech Report, September 2026), versus 39.3% for WooCommerce.\[1\]\[69\]
- **Custom storefront on a hosted checkout (Astro + Shopify Storefront API or Buy Button, or Astro + Stripe Checkout):** choose for catalogs under about 25 SKUs where brand presentation matters and the owner rarely edits products. Product data stays in Shopify/Stripe admin, so the owner can still edit it; checkout stays PCI-hosted.
- **Fully headless (Hydrogen, Next.js Commerce, Medusa):** do not use for small clients; it multiplies maintenance and hosting complexity for no conversion benefit at this scale. [Judgment, C]

**Platform the client already uses (house rule, added 2026-12-08).** The research's Shopify default
is for a store started from nothing. When the client already sells on a platform (Shopify,
Fourthwall, Etsy, Square, a print-on-demand service), start from that platform: list what it
cannot do against this module, and recommend a move only when a gap costs the client sales or
breaks a core [E] rule. Record the choice in the site's `DECISIONS.md`.
