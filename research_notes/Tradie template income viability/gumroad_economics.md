# Gumroad platform economics and realistic seller earnings (as of December 2026)

> **Method caveat for the report writer (read first).** In this session, direct page fetches were blocked for every host tried (gumroad.com, help.gumroad.com, sacra.com, indiehackers.com, mintlify.com, beehiiv.com) and the open-source `antiwork/gumroad` GitHub repo was not accessible. Everything below therefore rests on **web-search result summaries/snippets** of the linked pages, not on full-page reads. Links point to the page the search engine attributed the claim to. Where Gumroad's own pages are cited, the wording was relayed by the search tool or by a third-party blog quoting Gumroad, and should be re-verified on the live page before publication. Confidence labels: **[Primary-relayed]** = Gumroad's own page as surfaced by search; **[Secondary]** = third-party blog/analyst; **[Anecdote]** = individual seller report; **[Low-quality]** = likely SEO/AI-generated or self-interested data site.

## 1. What are Gumroad's current fees, and what does the seller net on $17 / $39 / $67 direct vs via Discover?

### Takeaway
Direct sales cost 10% + $0.50 plus card processing (2.9% + $0.30), i.e. about 12.9% + $0.80 per sale; Discover-originated sales cost a flat 30% with processing included. On these price points the seller keeps roughly 82-86% direct and 70% via Discover; Gumroad has been merchant of record since 1 January 2025 and collects/remits buyer-side sales tax/VAT/GST itself.

### Cited Findings
- **[Primary-relayed]** Gumroad's pricing page lists 10% per transaction for sales through a creator's profile or direct links, and 30% "when new customers find and buy from you through our discover marketplace". — [Gumroad pricing](https://gumroad.com/pricing), wording relayed via [Lilach Bullock, Gumroad fees](https://www.lilachbullock.com/gumroad-fees/)
- **[Secondary, consistent across 5+ 2026 guides]** Direct rate is 10% + $0.50 per transaction, no monthly fee; card processing of 2.9% + $0.30 is charged on top of the platform fee for direct sales. — [Dodo Payments](https://dodopayments.com/blogs/gumroad-fees-explained); [Checkout Page](https://checkoutpage.com/blog/gumroad-fees); [Sellfy](https://sellfy.com/blog/gumroad-pricing/)
- **[Secondary]** Discover sales are a flat 30% with all processing costs included, and the 30% is stated without the $0.50 attached. — [Latuos](https://latuos.com/gumroad-fees/); [Lilach Bullock review](https://www.lilachbullock.com/gumroad-review/)
- **[Secondary]** The 30% Discover rate applies even if the seller sends their own traffic to a product page and the buyer is attributed to Discover (i.e. attribution, not who did the marketing, sets the fee). — [Checkout Page](https://checkoutpage.com/blog/gumroad-fees)
- **[Conflict]** An unofficial Mintlify mirror of Gumroad's open-source docs describes Discover as a 10% base plus a 20% Discover fee, with the seller able to raise the "boost" fee from 30% up to 100% for better placement. Third-party guides agree that 30% is the minimum and a higher boost fee improves visibility. — [Mintlify mirror, affiliates/discover](https://www.mintlify.com/antiwork/gumroad/features/affiliates); [Wise blog](https://wise.com/us/blog/gumroad-fees)
- **[Primary-relayed]** Gumroad became merchant of record on 1 January 2025 (announced on X on 11 December 2024); its pricing page says it will collect taxes in regions where it has tax obligations as merchant of record. — [Gumroad taxes page](https://gumroad.com/taxes); [Indie Hackers repost of the announcement](https://www.indiehackers.com/post/were-becoming-a-merchant-of-record-IIgM9KJvYB8PqklM06bm)
- **[Secondary]** As MoR, Gumroad registers for and remits EU VAT, Australian GST and US state sales tax; this covers buyer-side indirect tax only and does not affect the seller's own income tax. — [InsightRaider tax answer](https://insightraider.com/en/answers/does-gumroad-handle-taxes-for-sellers) [Low-quality source, but consistent with Gumroad's own tax page]
- **[Conflict]** Competitors dispute the completeness of Gumroad's MoR status: Paddle says Gumroad does not take full liability for sales tax; a Creem comparison argues it is not a true MoR. Both are competitors with an interest in the claim. — [Paddle comparison](https://paddle.com/compare/gumroad); [Creem review](https://www.creem.io/blog/gumroad-review)
- **[Historical context]** The flat 10% fee replaced earlier tiered pricing in early 2023 (announced for 31 January), which drew seller backlash at the time. — [Indie Hackers thread](https://www.indiehackers.com/post/gumroad-is-going-to-increase-its-fees-to-10-for-everyone-jan-31st-ff59a0963e) (pre-2024; context only)
- **[Unverified]** Several 2026 blogs mention a "$20,000 monthly volume" rule that changes the rate; the search tool could not confirm it. Irrelevant at this seller's scale. — [Lilach Bullock, Gumroad fees](https://www.lilachbullock.com/gumroad-fees/)

### Inferences
Net per sale, computed from the fee schedule above (direct = price x 12.9% + $0.80; Discover = price x 30%). USD, before any FX spread on conversion to AUD and before the seller's own income tax:

| List price | Direct: total fees | Direct: seller nets | Direct: % kept | Discover: fee | Discover: seller nets | Discover: % kept |
|---|---|---|---|---|---|---|
| $17 | $2.99 | **$14.01** | 82.4% | $5.10 | **$11.90** | 70.0% |
| $39 | $5.83 | **$33.17** | 85.0% | $11.70 | **$27.30** | 70.0% |
| $67 | $9.44 | **$57.56** | 85.9% | $20.10 | **$46.90** | 70.0% |

- The fixed $0.80 hurts the $17 tier most (4.7% of price versus 1.2% at $67).
- Sales needed to net US$1,000/month, all direct: about 72 at $17, 31 at $39, or 18 at $67. All via Discover: about 84, 37 or 22.
- Because Gumroad is MoR, GST/VAT for AU/UK/NZ buyers is added at checkout and remitted by Gumroad, so the table applies to the tax-exclusive price. Whether tax is shown inclusive or exclusive of the list price for each country was not confirmed.
- An Australian seller still needs to treat net payouts as assessable income, and should get advice on whether GST registration is relevant given Gumroad (not the seller) is the supplier to the end buyer. No source found addresses the AU seller-side position specifically.

### Gaps
- Could not read gumroad.com/pricing or the fees help article directly; exact current wording, and whether PayPal-checkout purchases carry a different processing rate, is unverified.
- No source confirmed whether an international-card or currency-conversion surcharge is deducted from the seller on non-US buyers (AU/UK/NZ cards paying a USD price).
- The Discover "boost" mechanism (raising the fee above 30% for placement) is described only by an unofficial mirror and third-party blogs.

## 2. How much traffic and sales does Gumroad Discover generate for sellers without their own audience?

### Takeaway
No reliable published figure exists for Discover's share of sales, and the available evidence points to it supplying close to nothing for a brand-new account: a product is reportedly not even eligible for Discover until the account has genuine sales and passes a risk review. Gumroad is best treated as a checkout and delivery tool, not a source of buyers.

### Cited Findings
- **[Anecdote, Nov 2026]** An Indie Hackers seller with 17 Gumroad listings over five weeks reported 106 views in 30 days, "all Direct, none from Discover", and 0 sales, concluding new accounts get almost no distribution. — [Indie Hackers: Five weeks, 17 Gumroad listings, $0 in sales](https://www.indiehackers.com/post/five-weeks-17-gumroad-listings-0-in-sales-would-you-pivot-to-services-LJ28TL2mYuT97FAGGt5m)
- **[Anecdote]** A Next.js template seller with five products reported about 92 total visits, 10 free downloads and $0 in paid sales, describing it as a distribution problem, not a conversion problem. — [Indie Hackers: Next.js templates, months of work, $0](https://www.indiehackers.com/post/next-js-templates-months-of-work-0-in-revenue-here-is-what-i-got-wrong-25d7012907)
- **[Anecdote, opinion]** Two separate Indie Hackers posts are titled on the premise that "Gumroad has zero organic discovery". — [Post 1](https://www.indiehackers.com/post/gumroad-has-zero-organic-discovery-and-thats-actually-fine-e68bd40f4e); [Post 2](https://www.indiehackers.com/post/gumroad-has-zero-organic-discovery-im-cross-listing-my-data-product-everywhere-e9c4d8b629)
- **[Secondary, single blog relaying Gumroad]** Discover eligibility reportedly requires completed payout settings, at least US$100 from genuine sales, and risk-team verification. — [Lilach Bullock review](https://www.lilachbullock.com/gumroad-review/). An Indie Hackers commenter independently gives the same $100 threshold. — [Indie Hackers](https://www.indiehackers.com/post/launched-a-9-meeting-notes-to-action-items-kit-this-week-0-sales-so-far-what-would-stop-you-from-buying-948aba5577)
- **[Conflict]** Other blogs state the threshold as "$10 in genuine sales" or "after your first sale". — [Checkout Page](https://checkoutpage.com/blog/gumroad-fees); [roo.beehiiv beginners guide](https://roo.beehiiv.com/p/how-to-sell-on-gumroad-for-beginners-2026). All versions agree on the direction: zero-sales accounts are not surfaced.
- **[Secondary]** The unofficial docs mirror lists recommendable products as: not adult/services, published and live, with positive reviews/ratings, and not blocked by the seller. — [Mintlify mirror](https://www.mintlify.com/antiwork/gumroad/features/affiliates)
- **[Analyst]** Sacra characterises Gumroad as "not a destination marketplace" while also arguing Discover helps creator retention. — [Sacra: Gumroad not a destination marketplace](https://sacra.com/chat/h/cbee3727-0c4e-423b-b96b-4689a69c358a/); [Sacra: Discover fuels creator retention](https://sacra.com/chat/h/d0ee4550-8b3b-4a7b-8d5d-09da0f23a454/) (titles only; content not read)
- **[Low-quality, conflicting]** Business-model template sites claim Discover drove "roughly 28% of platform GMV in fiscal 2025", while another says creators report it contributing "roughly 10-15% of total revenue". Neither cites a primary source. — [canvasbusinessmodel.com](https://canvasbusinessmodel.com/products/gumroad-business-model-canvas); [businessmodelcanvastemplate.com](https://businessmodelcanvastemplate.com/products/gumroad-marketing-mix)
- **[Hypothetical, not data]** Checkout Page's fee model assumes a 90/10 direct/Discover split for illustration. — [Checkout Page](https://checkoutpage.com/blog/gumroad-fees)
- **[Low-quality]** One data site claims organic search drives 12% of Gumroad sales; it does not break out Discover. — [InsightRaider dataset](https://insightraider.com/en/data/gumroad-statistics-2026)
- **[Primary-relayed]** Gumroad's blog lists a Black Friday 2025 feature for all eligible products on Discover; no traffic figure given. — [Gumroad blog](https://gumroad.com/blog)

### Inferences
- Even taking the most generous unverified platform-wide figure (10-28% of GMV via Discover), that share accrues to products with existing sales velocity and reviews. A zero-history niche pack (trade/"tradie" business templates aimed at AU/UK/NZ) should be modelled at about 0% Discover contribution for the first months.
- The eligibility gate creates a cold-start loop: the seller must generate the first US$10-100 of genuine sales from their own traffic before Discover can contribute at all.
- Discover's buyer base and search demand are not broken out by country or category in any source found; nothing indicates meaningful demand there for AU/UK/NZ trades-business templates specifically.

### Gaps
- No Gumroad-published or founder-stated figure for Discover's share of GMV or of new-seller sales was found.
- Could not read the Gumroad Discover help article (79-gumroad-discover), so the exact current eligibility threshold ($10 vs $100 vs first sale) is unresolved.
- No category-level Discover traffic data for business/trades templates.

## 3. What is the distribution of seller earnings on Gumroad?

### Takeaway
Earnings are extremely concentrated: Gumroad's own 2020 data put the median creator at about $70 for the whole year while the top 1% took about 60% of payouts, and 2026 third-party scrapes still show roughly 44% of live products with $0 in sales. No current official median or "share earning over $1k/month" figure exists.

### Cited Findings
- **[Gumroad's own 2020 data via Sacra/secondary; pre-2024, possibly outdated]** Creators earned $142M on Gumroad in 2020 (+94% vs 2019); 8 creators made at least $1,000,000 and 179 made at least $100,000. Mean earnings were over $3,000 per creator but the **median creator made only about $70 in the year**, and the top 1% earned about 60% of the money. — [Sacra: Gumroad, the Android of the creator economy](https://sacra.com/research/gumroad-android-creator-economy/); [Silicon Florist summary of Gumroad's 2020 review](https://siliconflorist.com/2021/01/12/what-happened-in-the-gumroad-creator-community-in-2020/)
- **[Analyst]** Sacra estimates Gumroad revenue of $21M in 2023 (up 96% from $11M in 2022, driven by the fee increase), with GMV falling from a $185M peak in 2021 to $171M in 2023. — [Sacra: Gumroad at $21M](https://sacra.com/research/gumroad-at-21m/)
- **[Secondary citing SEC filings]** Gumroad's revenue was US$19.0M in 2024 and US$17.8M in 2025 (down about 6%, and about 14% below the $20.7M reported for 2023); net income US$4.3M (2024) and US$3.8M (2025), citing a filing dated 8 April 2026. — [bizgut.com](https://bizgut.com/founders/sahil-lavingia/gumroad/); filing header at [EDGAR Form C-AR, accession 0001532978-26-000003](https://app.edgar.tools/filing/1532978/0001532978-26-000003/formc)
- **[Conflict]** Latka reports 2024 revenue of $23.8M, versus $19.0M in the filing-derived figure. — [Latka](https://getlatka.com/companies/gumroad)
- **[Third-party tracker]** TrustMRR shows about $7.14M of Stripe-processed GMV in a recent 30-day window and about $878.6M all-time. — [TrustMRR](https://trustmrr.com/startup/gumroad)
- **[Low-quality data site, 2026]** InsightRaider's scrape of 146,271 public Gumroad products across 18 categories claims: 44% of products earned exactly $0; the "median active creator" earns $72/month; the top 1% earn $10,000+/month; one page states 99.5% of revenue went to the top 1% of sellers. — [InsightRaider: can you make a living on Gumroad](https://insightraider.com/en/answers/can-you-make-a-living-on-gumroad); [State of Gumroad 2026](https://insightraider.com/en/state-of-gumroad-2026); third-party write-up at [earninglivingonline.com](https://www.earninglivingonline.com/digital-product-passive-income-myth-gumroad-data-2026/)
- **[Caveats on that dataset]** Its pages disagree on the data window (Jan-Apr 2026; Jan 2024-May 2026; Jan 2024-Jun 2026) and on sample size (an older post cites 158,441 products, 28,000+ creators, $40.5M revenue, 44.6% at $0). Revenue is estimated from public sales counts, and it covers "active products only", so the $72/month median excludes creators with nothing live or nothing sold and is biased upward. — [InsightRaider blog](https://insightraider.com/en/blog/digital-product-market-research)
- **[Third-party tracker, unverified]** Profitable.app reports only about 2.5% of Gumroad products have a recorded sale, and among those the median product grosses roughly $88 over its lifetime. — [profitable.app Gumroad stats](https://profitable.app/gumroad/stats)
- **[Low-quality blog, unsourced]** "Most creators in the first year earn under $200/month" and "fewer than 20% of new Gumroad accounts generate more than $100 in their first 3 months". — [biztoolkit.co](https://www.biztoolkit.co/post/how-much-do-gumroad-sellers-make-in-2026)

### Inferences
- The 2020 official figure (median about $70 **per year**) and the 2026 scrape (median $72 **per month among active products with estimated revenue**) are not comparable; the 2020 figure is the only one grounded in Gumroad's own full payout data and is the more honest baseline for "typical seller".
- The 44% (InsightRaider) and 97.5% (Profitable.app) zero-sale figures conflict by a wide margin, probably because of different denominators (curated/visible products versus all listings ever created). The defensible statement is "somewhere between roughly half and the large majority of listings never record a sale".
- Platform GMV and revenue have been flat-to-declining since 2021-2023, so a new seller is entering a non-growing pool of buyer spend, with the bulk captured by established creators who bring their own audiences.
- If TrustMRR's about $7.1M/30 days is representative, annualised GMV is on the order of $85M through Stripe; that is not reconcilable with the $171M 2023 GMV unless a large share runs through PayPal or the tracker is partial. Treat as indicative only.

### Gaps
- No current (2024-2026) official median, percentile table, or count of creators earning over $1k/month was found. The share of sellers earning over $1k/month is unknown.
- Could not read Gumroad's public board-meeting decks, the 2026 annual-meeting material or the Form C-AR body; active creator counts and 2025 GMV are unverified. Low-quality sites give 2025 GMV anywhere from $72M to $420M.
- No founder statement from 2024-2026 on earnings distribution was located.

## 4. What do first-hand accounts from new sellers without an audience report for the first 3-12 months?

### Takeaway
Reports cluster at $0 to low tens of dollars in the first one to three months, with the main constraint being traffic (around 100 page views a month) not conversion; the positive outliers involve dozens of products and a year of sustained external promotion. All of this is anecdote with strong survivorship and self-promotion bias.

### Cited Findings
- **[Anecdote, 2026]** 17 listings, five weeks, 106 views in 30 days, $0 in sales; author considering a pivot to services. — [Indie Hackers](https://www.indiehackers.com/post/five-weeks-17-gumroad-listings-0-in-sales-would-you-pivot-to-services-LJ28TL2mYuT97FAGGt5m)
- **[Anecdote]** Five Next.js templates, "months of work", about 92 visits, 10 free downloads, $0 revenue. — [Indie Hackers](https://www.indiehackers.com/post/next-js-templates-months-of-work-0-in-revenue-here-is-what-i-got-wrong-25d7012907)
- **[Anecdote]** A finance kit for freelancers, three weeks live, $0 revenue. — [Indie Hackers](https://www.indiehackers.com/post/built-a-finance-kit-for-freelancers-three-weeks-live-0-revenue-3c667a7111)
- **[Anecdote]** A $9 meeting-notes kit, 0 sales in launch week; commenters note that a few days of low organic traffic makes zero sales "normal math". — [Indie Hackers](https://www.indiehackers.com/post/launched-a-9-meeting-notes-to-action-items-kit-this-week-0-sales-so-far-what-would-stop-you-from-buying-948aba5577)
- **[Anecdote]** "I made $47 in my first month on Gumroad"; the same author cites $319 total at time of writing, with a $12 Notion template as the seller. — [Medium](https://medium.com/@murilloloraana/i-made-47-in-my-first-month-on-gumroad-and-why-thats-actually-good-news-89a390e05189)
- **[Anecdote, success case]** One Medium author reports growing from $127 in January 2024 to $2,539 in December 2024 after launching 50+ products, of which only 8 made significant revenue. — [Medium: My Gumroad income breakdown](https://medium.com/write-a-catalyst/my-gumroad-income-breakdown-2-539-in-revenue-heres-what-worked-c0797855df76)
- **[Anecdote, sales-oriented]** "0 followers, 47 Gumroad sales" playbook; the same site's Notion-template guide says to expect zero to a handful of sales without an existing audience and notes Gumroad publishes no per-seller data. — [kupkaike.com playbook](https://kupkaike.com/blog/how-to-sell-digital-products-on-gumroad-without-audience); [kupkaike.com Notion guide](https://kupkaike.com/blog/how-to-sell-notion-templates-gumroad-2026)
- **[Low-quality blog]** Estimates 3-6 months of audience building before meaningful revenue for a seller starting from zero. — [biztoolkit.co](https://www.biztoolkit.co/post/how-much-do-gumroad-sellers-make-in-2026)
- **[Anecdote, practical]** One zero-sales case turned out to be listings with no file attached; sellers in these threads point to Pinterest SEO and to Etsy/Notion Marketplace as surfacing products more organically than Gumroad. — [Indie Hackers](https://www.indiehackers.com/post/five-weeks-17-gumroad-listings-0-in-sales-would-you-pivot-to-services-LJ28TL2mYuT97FAGGt5m)

### Inferences
- **Survivorship bias runs in both directions but mostly upward.** Income reports on Medium, blogs and Gumroad itself are written by people with something to show or sell (often a "how I did it" product); the far larger group who earned nothing mostly do not post. The "$0 after N weeks" Indie Hackers posts are a partial corrective but are themselves short-horizon (weeks, not 12 months).
- The one success case with numbers implies about a 16% product hit rate (8 of 50+) and a 12-month ramp to about $2.5k/month gross. That is a volume-plus-promotion strategy, not "list three packs and wait".
- At the observed cold-start traffic of about 100 views/month, a 3-tier pack would need an implausible conversion rate to produce even one sale a month. Illustrative only (conversion rate assumed, not sourced): at 2% visitor-to-buyer conversion, netting US$1,000/month from the $39 tier needs about 31 sales, i.e. roughly 1,500 targeted visitors a month that the seller must source themselves.
- A realistic planning range for a no-audience seller listing a $17/$39/$67 pack on Gumroad alone with no external traffic: **$0 to perhaps $50 total in the first three months**. Anything above that depends on off-platform acquisition (SEO, Pinterest, trade Facebook groups, paid ads, partnerships), not on Gumroad.

### Gaps
- No Reddit threads (r/gumroad, r/passive_income, r/Entrepreneur) surfaced in search, and none could be fetched; Reddit evidence is absent from these notes.
- No first-hand account specific to trades/"tradie" or small-business document templates, or to AU/UK/NZ buyers, was found.
- No verified 12-month longitudinal report from a seller who did zero external marketing.

## 5. Does Gumroad's API (v2) allow creating products and uploading files programmatically?

### Takeaway
Sources conflict, but the most recent evidence (2026) indicates the v2 API now does support creating products and uploading files via a multi-step presigned upload, whereas older documentation and a Help Center article say it is read/update-only. This must be confirmed against the live docs or with a test call before building on it.

### Cited Findings
- **[Primary-relayed, per search summary]** The official API page lists a product creation endpoint at the v2 products path, plus a files presign endpoint that returns an upload ID and a presigned URL per 100 MB part, with complete and abort endpoints for multipart uploads. — [Gumroad API docs](https://gumroad.com/api) (also served at [app.gumroad.com/api](https://app.gumroad.com/api))
- **[Community walkthrough, 2026]** The documented flow is: POST to create a draft product; presign the file; PUT bytes to the presigned S3 URL keeping each part's ETag; call complete; PUT the product with the file URL; then enable (publish). Presigned URLs expire in 900 seconds; the `files[]` field is a full replacement not an append; `upload_id` is single-use and complete is not retryable. — [DEV: Uploading a file to Gumroad's v2 API is a 4-step dance](https://dev.to/coldemailos/uploading-a-file-to-gumroads-v2-api-is-a-4-step-dance-nobody-documents-clearly-1534)
- **[Community, 2026]** The API returns "You must connect at least one payment method" if steps are done out of order; a payout method must be connected before a product can be published via API. — [DEV: Gumroad API payment-method error](https://dev.to/coldemailos/gumroad-api-you-must-connect-at-least-one-payment-method-what-it-means-and-the-order-you-have-p3)
- **[Community]** A GitHub "Gumroad Playbook 2026" claims a working Python toolkit "verified against the live v2 API, October 2026". — [github.com/yuhanbae/gumroad-playbook-2026](https://github.com/yuhanbae/gumroad-playbook-2026) (not inspected; unvetted third-party code)
- **[Third-party API catalogues]** Jentic lists `POST /products` "Create a product"; the Mintlify overview lists `POST /v2/products`. — [Jentic](https://jentic.com/apis/gumroad.com/gumroad); [Mintlify overview](https://www.mintlify.com/antiwork/gumroad/api/overview)
- **[Contradiction]** The Mintlify mirror's own create-endpoint page says "product creation via API is not currently supported. Please create products through the Gumroad dashboard", with an example 404 response. — [Mintlify: products/create](https://www.mintlify.com/antiwork/gumroad/api/products/create)
- **[Contradiction]** A Gumroad Help Center article is reported as saying creating products or uploading content with the API is not yet possible; a browser-automation skill page also says the v2 API cannot create products (which is why it automates the web UI). — [Gumroad Help: License keys](https://gumroad.com/help/article/76-license-keys); [browserless skill](https://www.browserless.io/skills/gumroad.com/upload-track-analyze-product)
- **[Established, uncontested]** Read/update/enable/disable/delete on products, plus sales, subscribers, licenses, variants, offer codes, custom fields and resource subscriptions (webhooks) exist in v2. — [Mintlify: products list](https://www.mintlify.com/antiwork/gumroad/api/products/list); [Mintlify: enable/disable](https://www.mintlify.com/antiwork/gumroad/api/products/enable-disable); [Mintlify: update](https://www.mintlify.com/antiwork/gumroad/api/products/update)

### Inferences
- The likeliest reconciliation is chronological: for years v2 had no create/upload endpoints (the Help Center and mirror text reflect that), and create plus presigned upload were added more recently (Gumroad open-sourced its codebase in 2025 and ships frequently). The contradictory pages are probably stale.
- Even if creation works, cover images, rich description formatting, Discover category/tags and tiered-pricing (variant) setup may need separate calls or the dashboard; none of the sources confirmed full parity with the UI.
- For three products, manual dashboard setup takes minutes; API support matters only if the plan involves generating many listings programmatically. Mass-generated listings also interact badly with the Discover risk review noted in section 2.

### Gaps
- The live API reference could not be opened, so exact endpoint paths, required OAuth scopes and parameter names are unconfirmed. A single authenticated test `POST /v2/products` would settle it.
- Rate limits and any policy on automated/bulk product creation were not found.

## 6. Payout mechanics and restrictions for sellers in Australia, the UK and New Zealand

### Takeaway
Australian and UK sellers must be paid to a local bank account (in AUD/GBP, via Stripe) rather than PayPal, Payoneer or Wise; payouts are weekly by default after a 7-day hold, with a US$10 minimum that several 2026 sources say is US$100 until the account is identity-verified. New Zealand appears to be a supported bank-payout country but this was not confirmed on a Gumroad page.

### Cited Findings
- **[Primary-relayed, undated]** "If you live (as in, have an address and the proper identification) in the USA, UK, Australia, or Canada, you must be paid out to your bank account" (i.e. Payoneer/Wise virtual accounts are not permitted for those countries). — [Gumroad Help: Payoneer, Transferwise and Gumroad](https://gumroad.com/help/article/223-payoneer-and-gumroad)
- **[Primary-relayed]** A minimum balance of US$10 is needed to receive a payout. — [Gumroad Help: Getting paid](https://gumroad.com/help/article/13-getting-paid)
- **[Conflict, 2026 secondary]** Several 2026 sites say the standard minimum rose to US$100 in March 2026; one says the $100 floor applies only until the account completes identity verification, after which it drops back to $10. — [roo.beehiiv: Gumroad fees 2026](https://roo.beehiiv.com/p/gumroad-fees-2026); [tagada.io](https://www.tagada.io/processors/gumroad/payouts); [InsightRaider](https://insightraider.com/en/answers/when-does-gumroad-pay-out)
- **[Secondary]** Australia's payout currency is AUD; bank payouts for Australia, the UK, Canada and euro accounts are sent on Wednesdays and take 2-7 business days to arrive; payouts include sales made through the previous Friday (UTC). — [Pocketsflow: Gumroad payouts explained (2026)](https://www.pocketsflow.com/blog/gumroad-payouts-explained); [Lilach Bullock: payout schedule](https://www.lilachbullock.com/gumroad-payout-schedule-and-minimum/)
- **[Secondary]** All sales have a minimum 7-day holding period before becoming eligible; sellers can choose daily, weekly, monthly or quarterly payouts and set their own threshold. — [Pocketsflow](https://www.pocketsflow.com/blog/gumroad-payouts-explained)
- **[Secondary]** Currency conversion is applied at the exchange rate at the time of sale, not at payout. No payout fee is stated for bank payouts. — [Pocketsflow](https://www.pocketsflow.com/blog/gumroad-payouts-explained); [paymentreview.com](https://paymentreview.com/reviews/gumroad/)
- **[Secondary]** PayPal payouts are USD-only, take 1-3 business days and carry a 2% fee; PayPal is the fallback where bank payouts are not supported or no bank account is set. Instant payouts exist for eligible sellers, with a 3% fee cited for the US; no Australia-specific instant payout fee was found. — [Pocketsflow](https://www.pocketsflow.com/blog/gumroad-payouts-explained); [paymentreview.com](https://paymentreview.com/reviews/gumroad/); [Mintlify mirror: payouts](https://mintlify.com/antiwork/gumroad/payments/payouts)
- **[Secondary]** Gumroad selects the payout processor automatically; Stripe is the default for bank payouts. — [Mintlify mirror: payments overview](https://mintlify.com/antiwork/gumroad/payments/overview)
- **[Secondary, NZ]** New Zealand is listed among direct-deposit (bank payout) countries, with NZD in a Gumroad country table. — [Wise blog](https://wise.com/us/blog/gumroad-fees)

### Inferences
- For an Australian seller the practical picture is: prices and balance in USD, payout to an Australian bank account in AUD, typically weekly, first money arriving roughly 2-3 weeks after the first sale (7-day hold, next Wednesday cycle, 2-7 business days transit), and only once the balance clears the minimum.
- At $17 per sale and near-zero early volume, a US$100 pre-verification minimum could strand early earnings for months; completing identity verification early matters.
- FX conversion at the sale-time rate means the seller bears USD/AUD movement only between pricing and sale, but the conversion spread Gumroad/Stripe applies is undisclosed in the sources found and should be assumed non-zero.
- The buyer's country (AU/UK/NZ) does not restrict payouts; restrictions attach to the seller's country of residence. UK and NZ rules matter only if the seller entity is based there.

### Gaps
- Could not read Gumroad's "Getting paid" article directly, so the current minimum ($10 vs $100), the exact AU/UK/NZ payout day, and whether NZ sellers are paid by bank or PayPal are unconfirmed on a primary source.
- Identity documents required for Australian sellers, whether an ABN is requested, and any new-account payout holds or reserve beyond the 7-day period were not found.
- No source states the FX spread on USD to AUD/GBP/NZD payouts or any cross-border payout fee.
