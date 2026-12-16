# Writing a brief the AI can build from

A brief is a one-page description of what you want built, written before any code exists. It has seven parts, and it is the cheapest place to get a project right.
{: .lede }

## Why write it down

Chapter 1, What AI coding tools can and cannot do, made the point that the assistant knows only what it is shown. Whatever you leave out, it fills in with a guess, and it does not tell you which parts were guesses. A brief replaces those guesses with your decisions.

It also gives every new session (each fresh conversation with the assistant) the same starting point, and it tells you when to stop, because it says what "finished" means.

## The seven parts

The parts are Purpose, Users, Inputs, Outputs, Rules, Not included and Done when.

### Purpose

Two or three sentences on the problem and why it is worth solving. Describe the situation as it is today, before any software. An assistant that knows the reason behind a request makes better small decisions than one that only has the request.

### Users

Say who will use the tool, how many of them, how often, and on what device. "Me, once a month, on my laptop" leads to a very different program from "twelve staff, daily, on their phones". Say how technical the users are, yourself included.

### Inputs

List everything the tool takes in: files, typed entries, data from another system. Be exact about format. For a file, give the column names and show a few real lines, with anything private replaced by made-up values. This part is easy to skip, and skipping it causes a great deal of rework.

### Outputs

Describe what the tool produces: a file, a screen, an email, a saved record. Give the file type, the name, where it is saved, and what it contains. If you already make the output by hand, a copy of last month's version is the best description there is.

### Rules

Rules are the things that must hold whatever happens. They include how to treat odd cases, such as blanks, duplicates and refunds, and what the tool must never do, such as changing your original files. Write each as one plain sentence. When you are unsure of a rule, say so and ask the assistant to list the options.

### Not included

Name what you are leaving out of this version. Assistants tend to add things nobody asked for, and each addition is more code to check. Good ideas that arrive halfway through go here too, for the next version.

### Done when

List the checks that would satisfy you. Each should be something you can do and see: run this, open that, compare these numbers. Where you can, include answers you already know. Chapter 7, Checking work you cannot read, builds on this list.

## A complete brief

This is the brief for the first worked project, the monthly report script. A script is a small program that does one job when you run it. A shop with three branches exports its sales each month as CSV files, which are plain text tables, and somebody builds a summary by hand in a spreadsheet file (the `.xlsx` kind). Chapter 11, Three worked projects, follows this brief through to a finished script.

```text
PROJECT BRIEF: Monthly sales report

PURPOSE
Each month I export one CSV file per branch from our till
system, then paste them together and build a summary by
hand. I want a script that produces the summary spreadsheet
in one step and replaces the copy and paste.

USERS
Me only, once a month, on my own computer. I am not a
developer. It must start with one command and tell me in
plain English if something is wrong.

INPUTS
- A folder of CSV files for one month, one file per branch.
- Every file has the same columns, in this order:
  Date, Branch, Category, Amount, Salesperson
- Date is day/month/year, for example 05/03/2025 is 5 March.
- Amount has two decimal places and no dollar sign. Amounts
  of 1,000 or more have a comma and sit in double quotes.
- Salesperson is sometimes blank. That is normal.
- Two sample rows, with the name made up:
  05/03/2025,North,Plants,24.50,J Citizen
  06/03/2025,North,Tools,"1,200.00",
- March's three exports are in the folder exports/march.
  I run those myself. Made-up files are in test-data.

OUTPUTS
- One spreadsheet file with three sheets, saved as
  output/march-summary.xlsx.
- Sheet 1: totals by branch and category.
- Sheet 2: totals by week.
- Sheet 3: every row left out, with the reason.

RULES
- Never change, move or delete the export files.
- Leave a row out only if Date or Amount is missing.
- List every row that is left out. Drop nothing silently.
- If a date does not fit day/month/year, stop and say which
  file and row. Do not guess.
- A negative Amount is a refund and is subtracted.
- Weeks run Monday to Sunday. The first and last weeks of
  a month can be part weeks.
- The exports hold real figures and staff names. Do not
  open or read anything in exports. Build with test-data.

NOT INCLUDED
- Charts.
- Emailing the report.
- Connecting to the till system.

DONE WHEN
- One command, run by me on March's exports, gives the
  spreadsheet.
- Every total matches the March report I made by hand, to
  the cent. The grand total is 48,210.50. Branch and category
  totals are in march-by-hand.txt.
- Weekly totals add up to the grand total.
```

The inputs are exact enough that the assistant does not have to guess a column name or a date format. The rules settle the awkward cases in advance. The "Done when" part contains figures worked out by hand, so there is a fixed target that does not depend on the assistant's word.

The exports are real company figures with staff names in them, so the brief keeps them away from the assistant. It builds against made-up files, and you run the real month yourself and compare the totals. Chapter 9, Secrets, safety and money, explains why this matters, at work most of all.

A brief does not guarantee that the assistant follows it. In Chapter 11, Three worked projects, mistakes still get through with this brief in place, and the checks catch them. What the brief does is make the mistakes detectable, because you wrote down what right looks like.

## A weak brief and its repair

Here is a typical first attempt, for the second worked project.

```text
Make me a website for my garden maintenance business with
a contact form. It should look professional and modern.
```

An assistant will build something from this straight away, and it will look plausible. Underneath, it will have invented the services, the area covered, the questions on the form and what happens when someone presses Send. Often the form looks right and delivers the message nowhere. You will then spend the session correcting guesses one at a time.

The same request with the seven parts filled in:

```text
PROJECT BRIEF: Website for a garden maintenance business

PURPOSE
One page that tells a visitor what we do and where, and
lets them send an enquiry. We have no website at present.

USERS
Members of the public, mostly on phones. I receive the
enquiries by email and update the text a few times a year.

INPUTS
- From me: the text in details.txt and four photos.
- From a visitor: name, an email address or phone number,
  and a message.

OUTPUTS
- One web page: what we do, suburbs covered, photos, form.
- Each enquiry arrives in my inbox.
- The visitor sees a confirmation.

RULES
- Readable on a small phone screen.
- The form does not send without a name, a way to reply
  and a message.
- My email address appears nowhere in the page.
- A line under the form says what happens to the details.
- No tracking of visitors.

NOT INCLUDED
- Online booking, payments, a blog, more pages.

DONE WHEN
- An enquiry sent from my phone reaches my inbox.
- An empty form is refused with a helpful message.
- The page is live at our own web address.
```

The repaired brief still leaves one decision open: how an enquiry becomes an email. A web page cannot send email on its own. It needs either an outside form service or a small back end, meaning code that runs on a server. You do not have to know the answer in advance. Ask the assistant to set out the options, with the cost and privacy implications of each, when it plans the work. A form also collects personal details, so read Chapter 9, Secrets, safety and money, before it goes live.

## How big a first project should be

Small enough that you can check all of it yourself. Use this test:

- [ ] I am the only user, or one of very few.
- [ ] It has one main input and one main output.
- [ ] I can work out the right answer by hand for a small example.
- [ ] It has no login, takes no payments and stores no personal data about other people.
- [ ] If it broke tomorrow, I could go back to doing the job by hand.
- [ ] The brief fits on one page.

The monthly report script passes every line, provided the staff names in the exports are kept away from the assistant as its brief requires, which is why it comes first. The website fails two, because the public visits it and its form collects their details. The equipment loan tracker fails several and belongs after you have finished something simpler.

If your idea is too big, cut it down to a first version that still does something useful. "A booking system for clients" becomes "a form that emails me a requested time".

Put everything you cut under "Not included". It becomes the list for version two.

## Putting the brief to work

Save the brief as a plain text file in your project folder, with a name such as `brief.md`. The `.md` ending marks a Markdown file, which is plain text with a few simple marks for headings and lists. A project brief template comes with this guide and has the seven headings ready to fill in.

Before any building, have the assistant test the brief for gaps: ask it to read the file, write no code, and list whatever is unclear, missing or contradictory. Prompt 2 in Chapter 12, Prompts you can copy, has the wording.

Answer the questions, add the answers to the brief, and ask once more. When the questions become trivial, the brief is ready.

A brief is allowed to change. When you learn something during building that alters what you want, update the file first and then ask for the change, so that the brief always describes the tool you actually have.
