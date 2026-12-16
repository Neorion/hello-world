"""
Builds the templates that ship with Build Software With AI.

Usage:  python3 products/ai-coding-guide/build_templates.py

Output goes to dist/ai-coding-guide/templates/:
  01-brief.md                  the seven-part brief, ready to fill in
  02-plan.md                   a plan file the assistant keeps up to date
  03-project-instructions.md   standing rules for the assistant
  04-Pre-Launch-Checklist.docx things to check before anyone else uses what you built
  05-Prompt-Card.pdf           the loop, the five checks and the key prompts on one page

The Word helpers are shared with the architect kit so both products look alike.
"""

import importlib.util
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "dist" / "ai-coding-guide" / "templates"
WORK = ROOT / "dist" / "ai-coding-guide" / "_build"

spec = importlib.util.spec_from_file_location("kit", ROOT / "products" / "architect-kit" / "build_templates.py")
kit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kit)

BRIEF = """# Brief: (name of the project)

Fill in every heading. Short and specific beats long and vague.
Delete the lines in brackets when you have written your own.
Chapter 4 of the guide explains each part and shows a finished example.

## Purpose
(What is this for, and what problem does it remove? Two or three sentences.)

## Users
(Who will use it, how many people, how often, and on what kind of device?)

## Inputs
(What goes in? Files, forms, typed text. Say the format and where it comes
from, and give a few sample lines with anything private replaced by made-up
values.)

## Outputs
(What comes out? A file, a page, an email. Give its name and where it is
saved, and describe exactly what it should contain.)

## Rules
(The things it must always or never do. How to treat blanks, duplicates,
dates, rounding, wrong input. What happens when something goes wrong.)

## Not included
(What you are deliberately leaving out of this version.)

## Done when
(Checks you can carry out yourself. Include at least one result you already
know the right answer to.)
"""

PLAN = """# Plan: (name of the project)

Ask your assistant to fill this in from brief.md before any code is written,
and to keep it up to date at the end of every session.

## Approach
(Language and main tools, in one or two sentences, with the reason.)

## Steps
Each step is small enough to build and check in one sitting.

| No. | Step | How I will check it | Status |
|---|---|---|---|
| 1 | | | Not started |
| 2 | | | Not started |
| 3 | | | Not started |

Status is one of: Not started, In progress, Checked and saved.

## Decisions
(Date, what was decided, and why. One line each.)

## Half finished or to come back to
(Anything left open at the end of the last session.)
"""

INSTRUCTIONS = """# Project instructions

Standing rules for the assistant. Many coding tools read a file like this at
the start of every session. The name and place they expect differ from tool
to tool, so ask your assistant what yours uses, and save this there.
Keep it to one page. Never put passwords or keys in this file.

## About this project
- Read brief.md and plan.md before doing anything.
- I am not a developer. Explain things in plain English and define any
  technical word the first time you use it.

## How to work
- Propose a plan and wait for my approval before writing code.
- Do one step from the plan at a time, then stop and tell me exactly how to
  check it myself.
- Do not add features, tools or libraries I have not agreed to.
- Do not change files that the current step does not need.
- If you are unsure or are guessing, say so.

## Safety
- Ask before deleting or overwriting files, and before running any command
  that installs software, costs money or sends data outside this computer.
- Never write passwords, keys or other secrets into code or into files that
  are saved in git. Tell me where they should go.
- Use made-up data for testing, never real personal data.
- Do not open real data files or the file that holds secrets. I will run
  real data myself and tell you the result.

## Saving
- Commit only when I say the step has passed my check. Tick the step in
  plan.md first, so the tick is part of the commit.
- Write commit messages that say what changed in plain English.
- At the end of a session, update plan.md and commit it.

## To run and test
(Ask the assistant to fill in the exact commands for this project.)
- Run it with:
- Run the tests with:
"""

CHECKLIST = [
    ("It does what the brief says", [
        "Every line under 'Done when' in the brief has been checked by me, not only by the assistant.",
        "I have tested it against at least one result I already knew the answer to.",
        "I have tried empty input, very large input, wrong input and duplicates.",
        "Someone other than me has used it once while I watched without helping.",
    ]),
    ("It is saved and can be recovered", [
        "All work is committed in git and 'git status' shows nothing waiting.",
        "A copy of the repository exists somewhere other than this computer.",
        "I know how to go back to the last working version.",
        "Any data it stores is backed up, and I have restored from the backup once to prove it works.",
    ]),
    ("Secrets and data", [
        "No passwords or keys appear in the code or in git history.",
        "Secrets are kept in environment variables or the hosting service's secrets settings.",
        "The file holding local secrets is listed in .gitignore and was never committed.",
        "It holds no personal data it does not need, and I know who can see what it does hold.",
        "If it uses my employer's data or was built in work time, I have checked that this is allowed.",
    ]),
    ("If other people can reach it", [
        "Every page that needs a login refuses a logged-out visitor, including when the address is typed in directly.",
        "Forms reject empty and nonsense input, and have some protection against automated spam.",
        "It is served over HTTPS.",
        "Any paid service it calls has a spending limit or an alert set.",
        "Error pages do not show code, file paths or keys.",
    ]),
    ("Looking after it", [
        "The project has a short read-me saying what it is, how to run it and how to put a new version online.",
        "I know what it costs each month and when each bill or renewal falls due.",
        "I know how I would find out if it stopped working.",
        "I have decided who looks after it if I cannot.",
    ]),
]

CARD_HTML = """<!doctype html><html><head><meta charset="utf-8"><style>
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body { font-family: Inter, Arial, sans-serif; color: #1b2a22; margin: 0; padding: 11mm 15mm 9mm; font-size: 9.3pt; line-height: 1.38; }
h1 { font-size: 20pt; margin: 0 0 1mm; letter-spacing: -.01em; }
.sub { color: #5b6676; margin: 0 0 4mm; }
h2 { font-size: 8pt; letter-spacing: .12em; text-transform: uppercase; color: #0f8a5f; margin: 0 0 2mm; }
.loop { display: flex; gap: 2mm; margin-bottom: 4.5mm; }
.loop div { flex: 1; background: #1b2a22; color: #fff; padding: 3mm; border-radius: 1.5mm; }
.loop b { display: block; font-size: 10.5pt; }
.loop span { font-size: 8.3pt; opacity: .85; }
.cols { display: flex; gap: 7mm; }
.cols > div { flex: 1; }
ol, ul { margin: 0 0 5mm; padding-left: 5mm; }
li { margin-bottom: 1.2mm; }
.p { border-left: 1mm solid #0f8a5f; background: #f1f7f4; padding: 2.2mm 3mm; margin: 0 0 2.4mm; border-radius: 0 1.5mm 1.5mm 0; }
.p b { display: block; font-size: 8pt; color: #0f8a5f; letter-spacing: .04em; text-transform: uppercase; margin-bottom: .6mm; }
.foot { margin-top: 3mm; color: #5b6676; font-size: 8.3pt; border-top: .3mm solid #d9dee6; padding-top: 2.5mm; }
</style></head><body>
<h1>The loop, on one page</h1>
<p class="sub">Keep this beside you while you work with a coding assistant.</p>
<h2>The loop</h2>
<div class="loop">
<div><b>1 Brief</b><span>Seven parts, written down in brief.md</span></div>
<div><b>2 Plan</b><span>Ask for a plan. Approve it before any code</span></div>
<div><b>3 Build one small step</b><span>One step from the plan, then stop</span></div>
<div><b>4 Check</b><span>You check it, using the five checks</span></div>
<div><b>5 Save</b><span>Commit to git. Then the next step</span></div>
</div>
<div class="cols"><div>
<h2>The brief has seven parts</h2>
<ol><li>Purpose</li><li>Users</li><li>Inputs</li><li>Outputs</li><li>Rules</li><li>Not included</li><li>Done when</li></ol>
<h2>Five checks for code you cannot read</h2>
<ol><li>Run it yourself</li><li>Test it against answers you already know</li><li>Ask for a plain-English explanation</li><li>Get a second review in a fresh session</li><li>Read the summary of what changed</li></ol>
<h2>Always try</h2>
<ul><li>Nothing: an empty file, an empty form</li><li>Too much: a huge file, a very long name</li><li>The wrong thing: text where a number goes</li><li>The same thing twice</li><li>Dates: day and month swapped, month ends</li></ul>
<h2>Stop and go back to your last save when</h2>
<ul><li>the same fix has failed twice</li><li>files you did not ask about are changing</li><li>you no longer understand what it is doing</li></ul>
</div><div>
<h2>Words to type</h2>
<div class="p"><b>Start of a session</b>Read brief.md and plan.md. Tell me what this project is, what is done and what comes next. Do not change anything yet.</div>
<div class="p"><b>Plan</b>Propose a plan in small steps I can check one at a time. For each step say how I will check it. Do not write code yet.</div>
<div class="p"><b>Build</b>Do step 3 of the plan only. When it is done, stop and tell me exactly how to run and check it.</div>
<div class="p"><b>Check</b>Explain in plain English what you changed and why. List anything you were unsure about or assumed.</div>
<div class="p"><b>Second review</b>(In a fresh session.) Review this project against brief.md. List anything that does not do what the brief says, and any risk to data or secrets. Do not change anything.</div>
<div class="p"><b>Fix</b>I expected X and got Y. Here is the full error message. Before changing anything, tell me what you think the cause is.</div>
<div class="p"><b>Save</b>The step passed my check. Tick it in plan.md, then commit with a message that says what changed.</div>
<div class="p"><b>Before anything risky</b>Before you run that, tell me what it will do, what it could delete or change, and how to undo it.</div>
</div></div>
<p class="foot">Never paste a password or key into a chat or into code. Never test with real personal data. If it will take payments, hold sensitive data, or matter to safety, get a professional to review it first.</p>
</body></html>"""


def build_checklist():
    doc = kit.new_document("Pre-launch checklist")
    doc.add_paragraph("Pre-launch checklist", style="Title")
    kit.guidance(doc, "Go through this before anyone else relies on what you have built. Tick a line only when "
                      "you have checked it yourself. If a line does not apply, write n/a. The section 'If other "
                      "people can reach it' applies to anything that is online.")
    kit.field_table(doc, ["Project", "Checked by", "Date"])
    total = 0
    for heading, items in CHECKLIST:
        doc.add_paragraph(heading, style="Heading 1")
        kit.table(doc, ["Check", "Done", "Notes"], [[i, "", ""] for i in items], [10.0, 1.5, 5.5],
                  body_height_cm=0.9, grey_body=False)
        total += len(items)
    doc.save(OUT / "04-Pre-Launch-Checklist.docx")
    return total


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(parents=True, exist_ok=True)
    (OUT / "01-brief.md").write_text(BRIEF)
    (OUT / "02-plan.md").write_text(PLAN)
    (OUT / "03-project-instructions.md").write_text(INSTRUCTIONS)
    count = build_checklist()
    card = WORK / "prompt-card.html"
    card.write_text(CARD_HTML)
    result = subprocess.run(["node", str(ROOT / "tools" / "render_pdf.js"), str(card),
                             str(OUT / "05-Prompt-Card.pdf"), "--cover"], capture_output=True, text=True)
    if result.returncode != 0 or "OVERFLOW" in result.stdout:
        sys.exit("Prompt card failed to render cleanly:\n" + result.stdout + result.stderr)
    from pypdf import PdfReader
    pages = len(PdfReader(OUT / "05-Prompt-Card.pdf").pages)
    if pages != 1:
        sys.exit(f"Prompt card is {pages} pages; it must be exactly 1")
    print(f"Templates written to {OUT.relative_to(ROOT)} (checklist has {count} checks, prompt card is 1 page)")
