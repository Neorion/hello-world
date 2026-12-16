# Tradie Paperwork Pack (Australia): listing and checkout setup

Everything needed to put this product on sale. The file to upload is
`dist/tradie-pack/Tradie-Paperwork-Pack-Australia.zip`.

## One-off setup (yours to do, about 10 minutes once the Gumroad account exists)

1. In Gumroad choose **New product**, type **Digital product**.
2. Paste the name, price, summary and description below.
3. Upload `dist/tradie-pack/Tradie-Paperwork-Pack-Australia.zip` as the content.
4. Upload `site/tradie-pack/img/cover.png` as the cover, and `sample-1.png` to `sample-4.png` as preview images.
5. Paste the receipt message below into the receipt settings.
6. Publish, copy the product link, and put it into the sales page (`site/tradie-pack/index.html`, the `CHECKOUT_URL` line near the top).

## Listing text

**Name:** Tradie Paperwork Pack (Australia)

**Price:** US$19

**Summary (one line):**
Quote, tax invoice, invoice, variation form, job pricing calculator and 22 customer messages for Australian sole traders and small crews.

**Description:**

> Paperwork for a small trade business in Australia: electricians, plumbers, carpenters, landscapers, painters, handymen. Set each file up once with your own details and use it on every job. The documents carry no branding, because they go to your customers under your name.
>
> **What is inside**
>
> - **Quote** (Word, one page). ABN and licence number, customer and site, scope of work, eight line items, what is not included, validity, deposit and payment terms, customer signature.
> - **Tax invoice** (Word, one page). For businesses registered for GST. Has a place for each item the ATO says a tax invoice must show, including the customer details needed for sales of $1,000 or more.
> - **Invoice** (Word, one page). For businesses not registered for GST. Not called a tax invoice, shows no GST, and says no GST has been charged.
> - **Variation form** (Word, one page). The change, its effect on price and time, and the customer's signature before the work starts.
> - **Job pricing calculator** (Excel, five sheets). Labour, materials with markup, other job costs, overheads and a target profit margin. Shows the price before GST, GST (which you can switch off if you are not registered), the price including GST, and the profit and margin you would make. A second sheet works out an hourly charge-out rate from the income you want, super, overheads and realistic billable hours. Comes with a worked example.
> - **Customer message scripts** (Word and plain text). 22 short messages for SMS and email: quote sent, follow-up, booking confirmation, running late, variation needed, job finished, invoice sent, three levels of payment reminder, asking for a review, declining a job and more.
> - **Guide** (PDF, 19 pages). How to use each file, quoting well, pricing, when GST registration is required, what a tax invoice must show, deposits and progress payments in general terms, getting paid, record keeping.
> - **Four filled-in examples** (PDF), one for each Word template, using a made-up business.
>
> **Good to know before you buy**
>
> - Australia only. The tax notes are Australian.
> - It is general information. It is not legal, tax or financial advice. Rules differ by state and territory and by trade.
> - Not included: contracts, completion or compliance certificates, and safety documents such as a SWMS. Licensing rules and the rules for home building contracts on larger jobs are set by each state and territory and are not covered. The quote is not a building contract.
> - The Word templates do not add up for you. You type the amounts in. The calculator does the sums for a job price.
> - The templates are standard .docx and .xlsx files, the formats used by Microsoft Word and Excel, Google Docs and Sheets, LibreOffice and Apple Pages. They were built and checked in LibreOffice. If a file does not display properly in your program, the refund below applies.
> - Licence for one business. 14-day refund: reply to your receipt.

**Tags:** tradie, australia, quote template, tax invoice template, variation form, job pricing calculator, sole trader, small business

**Receipt message:**

> Thank you for buying the Tradie Paperwork Pack. Unzip the download and open READ-ME-FIRST.txt, then the guide. The files you will use are in the "templates" folder. If anything is missing or will not open, reply to this email.

## Decisions that are yours

- **Price.** US$19 is on the listing and the sales page (the buttons read US$19). It has not been tested with buyers. Gumroad charges in US dollars, so the sales page says so. Australian buyers may expect Australian dollars: decide whether to say more about that.
- **Refund promise.** The listing and the sales page promise 14 days. Change both if you want different terms.
- **Seller name and contact.** The pack carries no brand, author name, web address or email address. Buyers can reach you only by replying to the Gumroad receipt. Decide whether that is enough.
- **Accuracy review.** The tax figures were checked against published ATO information in December 2026 using web search results, not by a tax professional. Consider paying an accountant or bookkeeper to read the guide (19 pages) before launch, and recheck the figures listed in its appendix each July.
- **Software claims.** The files were built and checked in LibreOffice only. The listing, the sales page, the guide and READ-ME-FIRST.txt name Microsoft Word, Excel, Google Docs, Google Sheets and Apple Pages as programs that use the .docx and .xlsx formats, and say plainly that the files were checked in LibreOffice. They do not say the files were tested in those programs. Open each file in Word, Excel, Google Docs and Google Sheets once before launch all the same: most buyers will use one of them.
- **Example business.** The filled-in examples use "Example Carpentry (sample only)" with an ABN of all zeros and phone numbers from the range set aside for fiction.
- **Sales page fonts.** The page loads its font from Google Fonts, the same as the other sales pages in this repository.

## What a buyer might expect that is not here

Say no to these plainly if asked, or treat them as ideas for a later version:

- invoices and quotes that add up by themselves (a spreadsheet version)
- a building contract, or state-by-state deposit and contract figures
- a receipt, statement or credit note template
- a letter of demand
- timesheets, job cards or a customer list
- safety documents and compliance certificates

## Rebuilding after an edit

```
python3 products/tradie-pack/build.py
python3 products/tradie-pack/package.py
```

Every line should print PASS. Then look at the page images in `dist/tradie-pack/_build/png/`.
The build checks that the page count and the message count in this file and on the sales page
match the product, and fails if they do not.
