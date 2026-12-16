# Build Software With AI: listing and checkout setup

Everything needed to put this product on sale. The file to upload is
`dist/ai-coding-guide/Build-Software-With-AI.zip`.

## One-off setup (yours to do, about 10 minutes once the Gumroad account exists)

1. In Gumroad choose **New product**, type **Digital product**.
2. Paste the name, price, summary and description below.
3. Upload `dist/ai-coding-guide/Build-Software-With-AI.zip` as the content.
4. Upload `site/ai-coding-guide/img/cover.png` as the cover, and `sample-1.png` to `sample-3.png` as preview images.
5. Paste the receipt message below into the receipt settings.
6. Publish, copy the product link, and send it back so it can be put into the sales page (`site/ai-coding-guide/index.html`, the `CHECKOUT_URL` line near the top).

## Listing text

**Name:** Build Software With AI: a practical guide for people who are not developers

**Price:** US$29

**Summary (one line):**
How to brief an AI coding assistant, check work you cannot read, keep it safe and finish real projects. 77-page guide plus five templates.

**Description:**

> AI coding assistants can turn a plain-English description into a working program in minutes. They are also sometimes wrong, and they sound just as sure when they are. If you cannot read code, you need another way to tell.
>
> This guide teaches one repeatable way of working that needs no programming knowledge.
>
> **What is inside**
>
> - **The guide (PDF, 77 pages).** Thirteen chapters and two appendices.
> - **Brief template.** The seven headings to fill in before you start.
> - **Plan template.** Steps, how you will check each, decisions, what is left.
> - **Project instructions file.** Standing rules for your assistant.
> - **Pre-launch checklist** (Word), 22 checks.
> - **One-page prompt card** (PDF).
>
> **Chapters**
>
> 1. What AI coding tools can and cannot do
> 2. Choosing a tool and setting up, including your first hour step by step
> 3. The words you need: about forty terms in plain English
> 4. Writing a brief the AI can build from
> 5. The loop: brief, plan, build one small step, check, save
> 6. Git: your undo button
> 7. Checking work you cannot read: five checks
> 8. When it goes wrong
> 9. Secrets, safety and money
> 10. Putting it online
> 11. Three worked projects: a report script, a one-page website, an internal app with a login
> 12. 30 prompts you can copy
> 13. Knowing the limits, and when to bring in a professional
>
> **Good to know**
>
> - It names no AI products, so it applies to whichever tool you use and does not go out of date when menus change.
> - It does not promise that you can build anything, or any result. It is clear about what needs a professional.
> - Single-user licence. 14-day refund: reply to your receipt.

**Tags:** ai coding, no code, non developer, automation, vibe coding, ai assistant, beginner programming, prompts

**Receipt message:**

> Thank you for buying Build Software With AI. Unzip the download and open READ-ME-FIRST.txt, then the PDF. The templates are in the "templates" folder. If anything is missing or will not open, reply to this email.

## Decisions that are yours

- **Price.** US$29 is the figure an independent review of the content judged fair. It has not been tested with buyers.
- **Refund promise.** The listing and the sales page promise 14 days. Change both if you want different terms.
- **Author name.** The guide carries no author name.
- **"Vibe coding" tag.** A common search term for this topic; remove it if you dislike it.

## Rebuilding after an edit

```
python3 tools/build_guide.py products/ai-coding-guide
python3 products/ai-coding-guide/build_templates.py
python3 products/ai-coding-guide/package.py
```

Every line should print PASS. If the page count changes, update "77" in this file and in `site/ai-coding-guide/index.html`.
