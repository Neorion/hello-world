# Writing brief: Build Software With AI (a guide for non-developers)

Working document for whoever writes or edits chapters. Not shipped to buyers.

## The reader

Someone comfortable with computers (spreadsheets, admin panels, maybe a little scripting years ago)
who is not a software developer and wants to build small, real, useful tools with an AI coding
assistant: a script that saves an hour a week, a simple website, a small internal app.
They are intelligent and busy. They do not know what a repository, dependency or environment
variable is until we tell them. They are paying for this, so every page must earn its place.

## Fixed structures (use these exact names and counts everywhere)

**Four kinds of tool:** chat assistant; editor assistant; coding agent (works in your project folder,
runs commands itself); app builder (browser-based, builds and hosts for you).

**The brief has seven parts:** Purpose, Users, Inputs, Outputs, Rules, Not included, Done when.

**The loop has five steps:** 1 Brief, 2 Plan, 3 Build one small step, 4 Check, 5 Save.
"Save" means a git commit. Always call it "the loop".

**Five checks for code you cannot read:** 1 Run it yourself, 2 Test it against answers you already
know, 3 Ask for a plain-English explanation, 4 Get a second review in a fresh session, 5 Read the
summary of what changed.

**Three worked projects (Chapter 11), also the running examples in earlier chapters:**
1. Monthly report script: combines a folder of CSV exports into one summary spreadsheet.
2. One-page website for a small business with a contact form.
3. Equipment loan tracker: a small internal web app with a database and a login.

## Chapters and files (in `content/`)

| File | Title | About |
|---|---|---|
| 00-start-here.md | Start here | What the guide is, who it is for, how to use it, what it will not do. ~450 words |
| 01-what-ai-can-do.md | What AI coding tools can and cannot do | Mental model: a fast, well-read assistant with no memory of your project beyond what it is shown, that can be confidently wrong. What is realistic for a non-developer and what is not. ~1,300 |
| 02-choosing-a-tool.md | Choosing a tool and setting up | The four kinds, when each fits, what to install (a code editor, git, the language runtime the tool asks for), accounts, how pricing generally works (subscription or pay per use) without quoting prices. ~1,500 |
| 03-words-you-need.md | The words you need | About 30 terms explained in one or two plain sentences each, grouped: files and folders, the terminal, code and languages, dependencies, git, web (front end, back end, API, database), running and deploying, secrets. ~1,600 |
| 04-the-brief.md | Writing a brief the AI can build from | The seven parts, one fully written example brief (project 1), a weak brief and its repaired version, how big a first project should be. ~1,600 |
| 05-the-loop.md | The loop: how to work with a coding assistant | The five steps in detail, asking for a plan first, small steps, when to start a fresh session, a project instructions file (a short file of standing rules the assistant reads each session), what a good session looks like. ~1,800 |
| 06-git.md | Git: your undo button | Why, the handful of commands (init, status, add, commit, log, diff, restore, branch optional), letting the assistant run git, commit messages, a remote copy as backup, what not to commit. ~1,400 |
| 07-checking.md | Checking work you cannot read | The five checks in detail, automated tests explained simply, known-answer testing with real examples for project 1, edge cases to always try (empty, huge, wrong type, duplicates, dates), signs the assistant is bluffing. ~1,800 |
| 08-when-it-breaks.md | When it goes wrong | Reading an error message, what to paste, the fix loop that goes nowhere and how to get out (go back to last save, smaller step, fresh session, different approach), common failure patterns. ~1,500 |
| 09-safety.md | Secrets, safety and money | API keys and environment variables, never pasting secrets into code or chat, permissions for coding agents and commands to be careful with, personal data and privacy, spending limits on paid services, licences of code and libraries, employer rules about using AI tools and company data. ~1,700 |
| 10-putting-it-online.md | Putting it online | When you need hosting at all, kinds of hosting (static site hosting, app platform, your own server) and when each fits, domains, HTTPS, backups, keeping it running, what changes when strangers can reach it. ~1,400 |
| 11-worked-projects.md | Three worked projects | Each project end to end: the brief, the plan the assistant proposed, the steps in order, what went wrong and how it was caught by the checks, what "done" looked like. Example dialogue is illustrative and labelled so. ~3,200 |
| 12-prompts.md | Prompts you can copy | About 30 prompts in groups (starting, planning, building, checking, fixing, explaining, finishing), each with a one-line note on when to use it. ~1,800 |
| 13-limits.md | Knowing the limits | What to get a professional for: taking payments yourself, storing sensitive personal or health data, anything safety-related, systems many people depend on. How to hand a project to a developer. Maintenance. ~1,100 |
| a1-glossary.md | Glossary | Alphabetical table, about 45 terms, one line each. |

## Format rules (the build breaks if these are ignored)

- First line of every file is `# Title`. Do not number it; numbering is automatic.
- Second paragraph is a one or two sentence summary followed on the next line by `{: .lede }`.
- Sections use `##`, subsections `###`. No `#` after the first line.
- Callouts: `!!! tip "Title"`, `!!! warn "Title"`, `!!! example "Title"`, `!!! say "Title"` (use `say`
  for words to type to the assistant), body indented four spaces.
- Tables in pipe syntax. Keep to 2 to 4 columns. Short time or number cells use `&nbsp;` (`20&nbsp;min`).
- Tick lists: `- [ ] item`.
- Commands and code in fenced blocks with a language (```` ```bash ````, ```` ```text ````). Keep every code
  line under 80 characters or it runs off the page.
- Copy the look of `products/architect-kit/content/03-design-round-method.md` and `11-your-questions.md`.
- No images, no HTML except `&nbsp;`, no links to websites, no emoji, no em dashes.

## Writing rules

- Plain English, Australian/British spelling, short sentences, second person ("you").
- Explain every technical word the first time it appears in a chapter, in a few words.
- Never claim personal experience ("in my experience", "I have seen"). No invented statistics,
  studies, testimonials or success stories. No promises of income or results.
- Stay tool-neutral. Do not name specific AI products, models, prices, menus or version numbers:
  they change. Say "your assistant" or "the coding agent". Well-known neutral tools may be named:
  git, GitHub as an example of a hosting service for repositories, Python, JavaScript, CSV, SQLite.
- Only state technical facts you are sure of. Git commands must be correct. If a detail varies by
  operating system or tool, say so and tell the reader to ask their assistant for the exact step.
- Be honest about limits and risk. Where advice could cost the reader money, data or their job
  (secrets, deleting files, company data, licences), give the cautious version.
- No filler, no motivational talk, no "in today's world". Avoid repeated "X, not Y" constructions
  and one-line dramatic closers.
- Cross-reference by chapter number and title exactly as in the table above.
