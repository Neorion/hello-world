# Three worked projects

The three running examples from earlier chapters, each taken from brief to finished. Every project shows its seven-part brief, the plan, the trips round the loop, and the mistakes the five checks caught before they did any harm.
{: .lede }

The projects, businesses, figures and every exchange with an assistant in this chapter are illustrative. They were written to show the method. Your assistant will word things differently, propose a different plan and make different mistakes.

Each project follows the loop from Chapter 5, The loop: how to work with a coding assistant: 1 Brief, 2 Plan, 3 Build one small step, 4 Check, 5 Save. Steps 3 to 5 repeat for every small step in the plan, so each project has a table of rounds. The checks are the five from Chapter 7, Checking work you cannot read, called by the names used there.

## Project 1. The monthly report script

A shop with three branches exports its sales from the till system as CSV files, which are plain text spreadsheets with one row per line. Once a month somebody pastes them together and builds a summary by hand.

### Step 1: Brief

| Part | What the brief said |
|---|---|
| Purpose | Combine the month's sales exports into one summary spreadsheet, replacing the monthly copy and paste. |
| Users | Me only. Run once a month on my own computer. |
| Inputs | A folder of CSV files, one per branch. Columns: Date (day/month/year), Branch, Category, Amount, Salesperson. Salesperson is sometimes blank. |
| Outputs | One spreadsheet with three sheets: totals by branch and category, totals by week, and a list of any rows left out, with the reason. |
| Rules | Never change or delete the export files. A row is left out only if Date or Amount is missing, and every row left out is listed. |
| Not included | Charts, emailing the report, connecting to the till system. |
| Done when | Run on March's exports, every total matches the March report I made by hand, to the cent. |

The last part is the most useful line in the brief. March already has answers known to be right, which makes check 2 possible from the first round.

### Step 2: Plan

!!! say "Asking for the plan"
    "Read the brief in brief.md. Do not write any code yet. Propose a plan as a numbered list of small steps, each of which I can check by running something. Tell me which language and libraries you would use and why."

!!! example "The plan that came back"
    Python, with one widely used library for reading CSV files and writing spreadsheets. Six steps: (1) read one export and print how many rows it has; (2) read every file in the folder and combine them; (3) totals by branch and category; (4) totals by week; (5) write the spreadsheet; (6) the sheet of rows left out, and a short README file explaining how to run the script.

### Steps 3 to 5: Build one small step, Check, Save

| Round | Step built | Check and result |
|---|---|---|
| 1 | Read one export | Run it yourself: the row count was the file's line count less one for the header. Saved. |
| 2 | Combine the folder | Run it yourself: 1,412 rows, the sum of the three files. Saved. |
| 3 | Totals by branch and category | Test it against answers you already know: grand total too low. Not saved until fixed. |
| 4 | Totals by week | Run it yourself: a March report showed sales in December. Not saved until fixed. |
| 5 | Write the spreadsheet | Test it against answers you already know: every figure compared with the March report. Saved. |
| 6 | Rows left out, README | Run it yourself, on a copy of the folder with a damaged file added. Saved. |

A save, here and in the other two projects, is a git commit with a message that says what now works:

```bash
git add .
git commit -m "Combine all exports in folder, row count checked"
```

### What went wrong and how it was caught

**Round 3: totals that silently skipped rows.** The hand-made March report said 48,210.50. The script said 46,975.00. Nothing crashed and no warning appeared. The output was a tidy table, and with no known answer to hold it against it would have been accepted.

*Caught by check 2, Test it against answers you already know.* Finding the cause took check 3, Ask for a plain-English explanation.

!!! say "Asking why"
    "The grand total should be 48,210.50 and the script gives 46,975.00. Do not change anything yet. Explain in plain English what the script does to each row between reading it and adding it to a total, and say how many rows reach the total."

!!! example "The explanation"
    The script reads 1,412 rows, removes every row that has an empty cell anywhere, and totals the remaining 1,396. Two of the sixteen removed rows have no Amount. The other fourteen have only a blank Salesperson, and each has a valid Date and Amount.

The assistant had added a tidy-up step nobody asked for. The fix was one instruction: leave a row out only when Date or Amount is missing, and list it. The grand total and all three branch totals then matched to the cent, and the step was saved.

**Round 4: a date read as month-first.** The weekly sheet for March listed small amounts in January, in February, and in every month from April to December. The exports write 5 March as 05/03/2025. The script had been left to guess the format and guessed month first, so that row became 3 May. Dates from the 13th onwards cannot be read that way, since there is no month 13, so those came out right and most of the sheet looked correct.

*Caught by check 1, Run it yourself,* by opening the output and reading it instead of trusting the message that the script had finished. The fix was to state the date format outright and to stop with a clear message on any date that does not fit. The brief had said day/month/year all along, and the assistant had not used it.

!!! tip "A right total can hide a wrong date"
    The grand total for March was correct while the dates were wrong, because every row was still counted once. One matching figure does not vouch for the others. Compare each kind of output with a known answer.

### What done looked like

- [ ] Grand, branch and category totals for March match the hand-made report to the cent.
- [ ] Weekly totals add up to the grand total and all fall in March.
- [ ] The rows-left-out sheet lists two rows with no Amount, and the file each came from.
- [ ] The export files are unchanged after the run.
- [ ] Following the README from a fresh terminal window (the place where you type commands) works.

Six saves, two of them delayed by a caught mistake. The script needs no hosting. April's report was made by putting April's exports in the folder and running one command.

---

## Project 2. The one-page website

A garden maintenance business wants a single page: what it does, the suburbs it covers, some photos and a way to send an enquiry.

### Step 1: Brief

| Part | What the brief said |
|---|---|
| Purpose | One page that tells a visitor what the business does and where, and lets them send an enquiry. |
| Users | Members of the public, mostly on phones. The owner receives enquiries by email. |
| Inputs | Text and four photos from the owner. From a visitor: name, an email address or phone number, a message. |
| Outputs | One web page. Each enquiry arrives in the owner's inbox. The visitor sees a confirmation. |
| Rules | Readable on a phone. The form does not send without a name, a way to reply and a message. The owner's email address appears nowhere in the page. No tracking. |
| Not included | Online booking, payments, a blog, more pages. |
| Done when | An enquiry sent from a phone reaches the owner's inbox, an empty form is refused, and the page is live on the business's domain over HTTPS. |

### Step 2: Plan

The assistant was asked for a plan and for one decision in particular: how the form's messages would reach the owner.

!!! example "The plan that came back"
    Plain HTML for the page and CSS for the styling, with no framework (a ready-made structure for larger sites), because one page does not need one. Static site hosting. For the form, two options: a form service that receives each message and emails it on, or a small program of your own on an app platform. The form service is recommended, since it leaves nothing of yours running. Seven steps: (1) page structure with the real text; (2) styling and phone layout; (3) photos; (4) the form on the page; (5) connect the form to the form service; (6) publish to the static host; (7) domain and HTTPS.

The form service was chosen for the reason given. Chapter 10, Putting it online, explains why a static site cannot receive a form by itself.

### Steps 3 to 5: Build one small step, Check, Save

| Round | Step built | Check and result |
|---|---|---|
| 1 | Page structure and text | Run it yourself: opened the page in a browser and read every word. Saved. |
| 2 | Styling, phone layout | Run it yourself: narrowed the browser window to phone width. Saved. |
| 3 | Photos | Run it yourself: the page was slow to appear. Photos resized, then saved. |
| 4 | The form on the page | Run it yourself: an empty form was accepted. Not saved until fixed. |
| 5 | Connect the form service | Run it yourself, then Get a second review in a fresh session: two rule breaks found. Not saved until fixed. |
| 6 | Publish | Run it yourself, on a real phone, using the host's test address. Saved. |
| 7 | Domain and HTTPS | Run it yourself: both the plain and the secure address tried. Saved. |

### What went wrong and how it was caught

**Round 4: a form that accepted empty submissions.** The assistant reported that the form was complete and showed a thank-you message. Pressing Send with every box empty also showed the thank-you message.

*Caught by check 1, Run it yourself,* by doing the wrong thing on purpose. The brief's Rules and its Done when line both said an empty form must be refused, so there was a specific thing to try. The fix marked the three fields as required and told the visitor what was missing.

**Round 5: an email address exposed to spam.** With the form service connected, a test enquiry arrived in the owner's inbox. Everything visible worked. Before saving, the project was given to a fresh session that had seen none of the earlier conversation.

!!! say "The second review"
    "You are reviewing a one-page website with a contact form, written by someone else. Read brief.md and then every file. List anything that breaks a rule in the brief, and anything a stranger or an automated program could misuse once this is public. Do not fix anything. Put the most serious first."

!!! example "What the review found"
    1. The owner's email address is written into the page as a hidden form field. Anyone who views the page's source, the code behind the page that every browser will show on request, can read it, and so can the programs that collect addresses for spam. This breaks a rule in the brief. 2. The required-field check runs only in the visitor's browser. A program that sends straight to the form service skips it, so empty and automated messages will still arrive. 3. Nothing limits the length of a message.

*Caught by check 4, Get a second review in a fresh session.* The first session had written that hidden field and had no reason to question its own work. The page looked identical with or without the problem, so running it could not have found it.

The destination address was moved into the form service's own settings, where visitors cannot see it. The service's spam filtering was switched on and set to reject messages with an empty body. A hidden extra field was added that a person never sees and a simple automated program tends to fill in, so that anything arriving with it filled is discarded. A length limit went on the message box. None of this stops all spam. It removes the easiest routes in.

!!! warn "A key in the page is public"
    A form service may give you an identifier to put in the page and a separate secret key for managing the account. Anything in a web page can be read by every visitor. Ask your assistant which of the two the page needs, and keep the other out of the code altogether. See Chapter 9, Secrets, safety and money.

### What done looked like

- [ ] An enquiry sent from a phone on mobile data arrived in the owner's inbox.
- [ ] An empty form, and a form with only a name, were both refused with a clear message.
- [ ] Searching the published page's source for the owner's email address found nothing.
- [ ] The page opened on the business's domain, and the plain address moved on to the secure one.

Seven saves. The domain was registered in the owner's name with automatic renewal on.

---

## Project 3. The equipment loan tracker

An office lends cameras, projectors and laptops to about twenty staff and tracks them on a paper sheet that is often wrong. With a database, a login and more than one user, this is the hardest of the three projects and the one where a missed mistake matters most.

### Step 1: Brief

| Part | What the brief said |
|---|---|
| Purpose | Replace the paper sign-out sheet so staff can see what is out, who has it and when it is due back. |
| Users | About twenty staff, who can view everything. Two administrators, who add equipment, record loans and returns, and manage accounts. |
| Inputs | Equipment (name, and the asset tag number on its sticker). Staff accounts. Loans (item, borrower, date out, date due). Returns. |
| Outputs | A list of all equipment with its status. A list of overdue loans. A loan history for each item. |
| Rules | Nothing is visible without logging in. Only administrators change anything. An item on loan cannot be lent again until it is returned. Passwords are never stored in readable form. No secrets in the code. |
| Not included | Email reminders, barcode scanning, booking ahead, a phone app. |
| Done when | The administrators have run a week of real loans in it beside the paper sheet and the two agree, every page refuses a logged-out visitor, and a backup has been restored once. |

The Not included list earned its place. The assistant offered email reminders twice during the build, and both times the answer was to point at the brief.

### Step 2: Plan

!!! example "The plan that came back"
    Python with a small, widely used web framework (ready-made code for handling pages and logins), and SQLite for the database because one file is enough for twenty users. Eight steps: (1) an app that shows one page; (2) database tables and the equipment list; (3) lending and returning; (4) the rule against lending an item twice, with automated tests; (5) login; (6) the administrator role; (7) the overdue list; (8) publish to an app platform with storage that survives updates, and set up backups.

Login comes fifth, although the rules say nothing is visible without it. That was accepted because the earlier steps would run only on the builder's own computer, with one line added to the project instructions file: no real staff names or real data until step 6 is saved.

### Steps 3 to 5: Build one small step, Check, Save

| Round | Step built | Check and result |
|---|---|---|
| 1 | One page | Run it yourself. Saved. |
| 2 | Tables, equipment list | Run it yourself: five made-up items added and listed. Saved. |
| 3 | Lending and returning | Run it yourself: each item lent and returned. Saved. |
| 4 | No double lending | Test it against answers you already know: six cases written out first, all passed. Saved. |
| 5 | Login | Run it yourself, then Read the summary of what changed: two problems found. Not saved until fixed. |
| 6 | Administrator role | Get a second review in a fresh session: one problem found. Not saved until fixed. |
| 7 | Overdue list | Test it against answers you already know: loans due yesterday, today and tomorrow. Saved. |
| 8 | Publish and backups | Run it yourself, on the published address, logged out and logged in. Saved. |

In round 4 nothing went wrong, and the reason is worth noting. Before any code was written, six cases were listed with the answer each should give: lend a free item (allowed), lend an item already out (refused), return it and lend it again (allowed), and so on. The assistant turned the list into automated tests, small programs that run the cases and report pass or fail. Every later round ended by running them, so a change that broke the rule would have shown up at once.

### What went wrong and how it was caught

**Round 5: a page that opened for a logged-out user who typed its address.** The login page worked. A wrong password was refused, a right one was accepted, and logging out returned to the login page. Then, still logged out, the address of the equipment list was typed into the browser's address bar, and the full list appeared.

*Caught by check 1, Run it yourself.* The explanation, when asked for, was that the login requirement had been added to the home page only. Every other page was open to anyone who knew or guessed its address.

!!! say "Asking for a fix that lasts"
    "Change the approach so that every page requires a login unless it is on a short list of public pages, and the only page on that list is the login page. Then add an automated test that requests every page while logged out and fails if any of them shows content."

Protecting pages one at a time leaves the next new page open by default. Requiring a login everywhere, with named exceptions, means a forgotten page fails safe.

**Round 5 again: a secret key written into the code.** At the end of the step the assistant summarised what it had changed. One line read: "Set the session secret key in app.py." The app uses that key to sign the small record in the browser that says who is logged in. Anyone who knows the key can forge that record.

*Caught by check 5, Read the summary of what changed.* The brief said no secrets in the code, and the summary said in plain words that one had been put there. The app was changed to read the key from an environment variable, a named setting kept outside the code. Then a new key was generated and the old one thrown away. The old key had never been committed, because the round had not been saved, but it had appeared in a file and in the conversation, and replacing a key at this stage costs nothing. A secret that has reached a commit or a remote repository takes more care, and Chapter 9 covers it.

**Round 6: a hidden button with an open address behind it.** Staff no longer saw the buttons for adding equipment or recording a return. A fresh session was asked what a logged-in staff member could do that the brief reserved for administrators.

!!! example "What the review found"
    The administrator buttons are hidden from staff, but the addresses those buttons send to do not check who is asking. A staff member who sends a request to the right address can record a return or delete an item. Passwords are stored hashed, meaning scrambled in a way that cannot be reversed, as the brief requires.

*Caught by check 4, Get a second review in a fresh session.* Hiding a button changes what people see and does nothing to the address behind it. The fix put the administrator check on each action itself. A staff account was added to the automated tests to try every administrator action and expect a refusal.

### What done looked like

- [ ] A week of real loans matched the paper sheet. The one difference was traced to the paper sheet.
- [ ] Every page except the login page refused a logged-out visitor, on the published address too.
- [ ] A staff account could not perform any administrator action, by button or by address.
- [ ] The automated tests passed, including the six lending cases.
- [ ] No secret appeared in the code. The key lived in the platform's settings.
- [ ] The database was restored from a backup into a test copy of the app, with every loan present.
- [ ] IT had agreed to where the app was hosted and to what staff details it held.

Eight saves over several sessions, each session started fresh with the brief, the project instructions file and the plan.

## What the three projects have in common

Every serious mistake in this chapter produced something that looked finished. A total appeared, a thank-you message showed, a login page worked, and the assistant reported success each time.

The mistakes were caught because the brief said what right looked like before any code existed. The March figures, the rule about the owner's address and the rule that nothing is visible without a login each became a specific thing to try. A vague brief would have given the checks nothing to hold the work against.

No single check found everything. Running the page could not reveal a hidden email address, and a review could not know that March should total 48,210.50. Use all five, and delay the save until the step in front of you has passed.
