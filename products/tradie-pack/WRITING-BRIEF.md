# Writing brief: Tradie Paperwork Pack (Australia)

Working document for whoever writes or edits the guide, the templates or the scripts. Not shipped to buyers.

## The reader

A sole trader or the owner of a small crew in Australia: electrician, plumber, carpenter, landscaper,
painter, handyman. Good at the trade, short of time, reads on a phone. Not an accountant.

## Fixed facts (use these exact figures everywhere; recheck each July)

| Point | Figure | Source |
|---|---|---|
| GST registration | GST turnover of $75,000 or more; register within 21 days | ATO, Registering for GST |
| Tax invoice on request | Within 28 days; not required for sales of $82.50 or less including GST | ATO, Tax invoices |
| Tax invoice contents | Seven items; buyer's identity or ABN as well for sales of $1,000 or more | ATO, Tax invoices |
| Not registered for GST | Invoice must not say "tax invoice" | ATO, Setting up your business invoices |
| Super guarantee | 12% since 1 July 2025 | ATO, Super guarantee |
| Business records | Generally at least 5 years | ATO, Record keeping for business |

Do not state deposit caps, contract thresholds, licence thresholds or warranty periods. They differ by
state and change. Tell the reader to check with their state or territory regulator.

## Fixed structures

- One product, one price. No tiers.
- No brand, author name, web address or email address anywhere in the pack.
- No header, footer or branding in the Word templates.
- Not included, and said so: contracts, completion or compliance certificates, safety documents.
- 22 message scripts. The guide refers to them by number: keep the numbers in step (the build checks).
- The worked example (deck repair, quote Q-0142) runs through the quote, the variation, the tax invoice,
  the calculator and Chapter 3. If one figure changes, change them all. `EXPECTED_JOB` and
  `EXPECTED_RATE` in `make_calculator.py` are hand-worked answers: work them out again by hand.

## Format rules for the guide

Same as `products/ai-coding-guide/WRITING-BRIEF.md`: first line `# Title`, then a one or two sentence
summary followed by `{: .lede }`, sections with `##`, callouts with `!!! tip|warn|example "Title"`,
pipe tables of 2 to 4 columns, tick lists with `- [ ]`. No images, no links, no emoji, no em dashes.
The guide must stay between 12 and 20 pages.

## Writing rules

- Plain Australian English, short sentences, second person. Australian spelling (licence, labour).
- No claimed personal experience. No statistics. No testimonials. No promises of income or results.
- Every legal or tax point is general information. Say who to check with.
- Messages: polite, short, no threats, no legal claims, no late fees or interest.
