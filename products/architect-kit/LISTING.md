# Selling the Solution Architect Interview Kit

Everything to paste into the checkout platform, and the steps to go live. Written for Gumroad; the same text works on Lemon Squeezy or Payhip.

## Files

| What | Where |
|---|---|
| The product to upload | `dist/architect-kit/Solution-Architect-Interview-Kit.zip` |
| Cover image | `site/architect-kit/img/cover.png` |
| Preview images | `site/architect-kit/img/sample-1.png`, `sample-2.png`, `sample-3.png` |
| Sales page | `site/architect-kit/index.html` |

## One-off setup (about 20 minutes, only you can do this)

1. Create a Gumroad account and complete the payout details (bank account, identity check).
2. New product → Digital product. Name and price as below.
3. Upload the ZIP as the product file.
4. Upload the cover and the three preview images.
5. Paste the description, summary and receipt message from this page.
6. Set the product URL ending to `architect-interview-kit` and publish.
7. Buy it once yourself with a 100% discount code to confirm the download and receipt work.
8. Send the product link back so it can be put on the sales page buttons before the page is published.

After this, checkout, tax collection, file delivery and receipts are automatic.

## Listing fields

**Name**

The Solution Architect Interview Kit

**Price**

US$49 (suggested). Charge one price; no launch discount is needed.

**Summary (one line under the name)**

A method for the design round, four worked scenarios, a 72-question bank, a 30-day plan and five editable templates.

**Description**

> **Walk into the design round with a method, not a memory test.**
>
> A solution architect interview is not a knowledge quiz. You are given a problem with half the information missing, and the panel watches how you find the real constraints, lay out the options, choose one and explain what it costs.
>
> This kit teaches a seven-step method you can run under pressure, then gives you the material to practise it.
>
> **What you get**
>
> - **The guide (PDF, 69 pages).** Twelve chapters with diagrams and example answers.
> - **Solution Design Document** template (Word).
> - **Architecture Decision Record** template with a worked example (Word).
> - **Requirements and quality attributes checklist**, 58 questions (Word).
> - **Options and trade-off matrix** with the arithmetic done for you and a worked example (Excel / Google Sheets).
> - **Project story worksheet** for the three stories you will be asked about (Word).
>
> **Inside the guide**
>
> 1. What the interview is really testing
> 2. The interview loop, stage by stage
> 3. A method for the design round
> 4. Quality attributes and the numbers behind them
> 5. Ten trade-offs you must be able to argue both ways
> 6. Four worked scenarios: a cloud migration, a post-acquisition customer view, a telemetry platform, an AI support assistant
> 7. The project deep dive
> 8. Stakeholder and behavioural questions
> 9. Case studies and presentations
> 10. Technical question bank: 72 questions with what a strong answer covers
> 11. Your questions, warning signs and the offer
> 12. The 30-day plan
>
> **Who it is for**
>
> Senior engineers and tech leads going for a first architect role, specialists moving across from infrastructure, integration or data, and working architects who have not interviewed for a while.
>
> **What it is not**
>
> It contains no leaked questions from any employer, it is not certification prep, and it does not cover coding interviews. It cannot guarantee a job. It helps you present the experience you already have, in the order interviewers need to hear it.
>
> **Format and licence**
>
> One ZIP file: a PDF, four .docx files and one .xlsx file. Not tied to any cloud provider. Single-user licence: use the templates in your own work, please do not redistribute them.
>
> **Refunds**
>
> Not what you expected? Reply to your receipt within 14 days for a refund.

**Tags**

solution architect, interview preparation, system design, software architecture, career, templates, enterprise architecture, cloud architecture

**Receipt / thank-you message**

> Thanks for buying the Solution Architect Interview Kit.
>
> Download the ZIP, open READ-ME-FIRST.txt, then start with the "Start here" page of the guide. If you have a month, follow the 30-day plan in Chapter 12. If the interview is this week, read Chapter 3 first.
>
> If anything is unclear or a file will not open, reply to this email.

## Decisions that are yours

- **Price.** US$49 is a starting suggestion. It has not been checked against competing products or tested with buyers.
- **Refund policy.** The sales page and description promise a 14-day refund. Change both if you want a different policy.
- **Author name.** The guide currently shows only the product name, not a person. Adding your name and background would help sales; check your employment contract's side-work clause first.
- **Support address.** Buyers will reply to Gumroad receipts, which go to your account email.

## Rebuilding after an edit

```
python3 tools/build_guide.py products/architect-kit
python3 products/architect-kit/build_templates.py
python3 products/architect-kit/package.py
```

Each prints PASS/FAIL lines. Upload the new ZIP to the product; existing buyers get the update in their library.
