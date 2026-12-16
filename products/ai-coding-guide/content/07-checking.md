# Checking work you cannot read

You do not have to read code to know whether it works. You have to know what the right result looks like and test for it on purpose. This chapter gives you five checks, the inputs that break most programs, and the signs that an assistant is claiming more than it has done.
{: .lede }

## The five checks

An assistant will tell you the work is finished and correct in the same confident tone whether or not it is. Its word is not evidence. These five checks are.

| Check | What it catches | When to use it |
|---|---|---|
| 1&nbsp;Run it yourself | Work that does not run, or does the wrong thing visibly | Every step |
| 2&nbsp;Test it against answers you already know | Wrong results that look plausible | Every step that calculates, filters or stores something |
| 3&nbsp;Ask for a plain-English explanation | Misunderstood requirements and hidden assumptions | Each new piece of logic |
| 4&nbsp;Get a second review in a fresh session | Mistakes the first session cannot see in its own work | Before you rely on the result, and for anything risky |
| 5&nbsp;Read the summary of what changed | Changes you did not ask for | Every step, before you save |

Checks 1 and 5 take a minute or two and belong in every turn of the loop. The others take longer, and you use them in proportion to what a mistake would cost.

### Check 1. Run it yourself

Run the program on your own computer and look at what comes out. Do not accept the assistant's report that it ran. Ask for the exact command, type it, and watch.

For a script, open the output file and look at it properly: the right columns, a sensible number of rows, figures of a believable size. For a website or app, use it the way a real person would. Click every button, fill in every form, press the back button, try it on a phone.

Then use it the way a careless person would. Leave a required box blank. Type letters where a number belongs. Click submit twice.

### Check 2. Test it against answers you already know

This is the strongest check you have, because it needs no knowledge of code at all. Give the program an input for which you already know the correct output, and compare.

You already hold known answers. Last month's report that you built by hand is one. A calculation you can do on paper is another. The later section on known-answer testing shows how to set this up for the monthly report script.

### Check 3. Ask for a plain-English explanation

Ask the assistant to describe what the code does, step by step, in words. You are comparing its account against your understanding of the job.

!!! say "Asking for an explanation"
    "Explain in plain English what this script does with each file, step by step, as if to someone who has never programmed. Include every rule it applies and every case it skips or ignores. List any assumptions you made that are not in the brief."

Read the answer slowly. The useful finds are sentences such as "rows with no date are skipped" or "amounts are rounded to whole dollars". Each one is a decision the assistant made for you. Decide whether you agree, and put the ruling in your brief.

An explanation describes what the assistant believes the code does. It can be wrong, which is why this check sits alongside checks 1 and 2 and does not replace them.

### Check 4. Get a second review in a fresh session

An assistant reviewing its own work in the same conversation tends to agree with itself. A new session has no memory of the choices already made and reads the code cold.

!!! say "Asking for a second review"
    "You are reviewing a project you have not seen before. Read brief.md, then read the code. Do not change anything. List: anything in the brief that the code does not do, anything the code does that the brief did not ask for, inputs that would give a wrong result or a crash, and anything unsafe. Order the list by how serious each item is."

You will get a list. Some items will be real, some will be matters of taste, and some will be mistaken. Take the serious ones back to your working session one at a time, and for each ask for a small test that shows the problem before anything is changed.

If you have access to a second, different assistant, using it for the review can catch more, because different tools make different mistakes. Check that sharing the code with another service is allowed before you do; see Chapter 9, Secrets, safety and money.

### Check 5. Read the summary of what changed

After each step, ask what changed, and compare the answer with git's own record. Git is the version tool from Chapter 6, Git: your undo button.

!!! say "Asking what changed"
    "List every file you created, changed or deleted in this step, and say in one sentence each what changed and why."

Then run `git status` yourself. It lists every file that is new or altered since your last commit, which is your last saved snapshot. The two lists should match. Look for three things: files changed that have nothing to do with the step, files deleted, and far more change than the step should have needed. Any of these is a reason to ask questions before you save.

## Known-answer testing for the report script

Take the monthly report script, which combines a folder of CSV exports (plain-text tables) into one summary. Your columns will differ from this example, but the method carries over.

Make a folder called `test-data` with three tiny files that you write yourself. Keep them small enough to add up in your head.

| File | Rows | Amounts | Total |
|---|---|---|---|
| `north.csv` | 3 | 100.00, 250.50, 49.50 | 400.00 |
| `south.csv` | 2 | 1,200.00 and a refund of -200.00 | 1,000.00 |
| `west.csv` | 0 | Header line only | 0.00 |

Before you run anything, write down what the summary must show: 5 rows read, three files listed, a grand total of 1,400.00.

These three files are small, but each one sets a trap. The first has cents that must add up exactly. The second has a comma inside a number and a negative amount. The third is empty. If the script reports a total of 1,600.00, it has treated the refund as positive. If it reports 200.00 or stops with an error, it could not read the number with the comma. If `west.csv` is missing from the summary, the script drops empty files, and you need to decide whether that is what you want.

Then add the second kind of known answer: real history. Copy the exports from a month you have already reported by hand into a separate folder, run the script on them, and compare every figure with the report you made. A difference means one of the two is wrong. Sometimes it is the old manual report, which is worth knowing as well.

!!! tip "Write the expected answer first"
    Decide the correct result before you see the program's output. If you look first, a plausible wrong number is easy to accept.

## Automated tests, explained simply

An automated test is a small piece of code that runs your program with a fixed input and compares the result with an expected answer. It reports pass or fail. A project can have dozens of them, and one command runs them all in seconds.

Their value is repetition. You checked the totals by hand today. Next week the assistant changes something nearby, and the totals quietly break. A test that reruns your check after every change catches that.

You do not write the test code. You supply the known answers, and the assistant turns them into tests.

!!! say "Turning known answers into tests"
    "Write automated tests using the files in test-data. The expected results are: 5 rows read, north total 400.00, south total 1,000.00, west total 0.00, grand total 1,400.00. Show me the command that runs the tests, and do not change the script itself in this step."

Run the command yourself and read the result. Ask for the tests to be listed in plain English, so you know what is covered.

Three cautions apply.

- **The expected answers must come from you.** If the assistant writes the code and also works out the expected answers by running that code, the test only confirms that the program agrees with itself.
- **A passing test proves only what it tests.** Ten passes on ten trivial checks say little. Ask what is not covered.
- **Watch for tests being changed to pass.** When a test fails, the right fix is usually in the program. If the assistant edits the expected answer, deletes the test or marks it to be skipped, ask why, and compare the new expected answer with your own figures.

## Edge cases to always try

Programs written by assistants usually handle the ordinary case well. They fail at the edges. Try these five on anything you build.

| Edge case | What to try | What often goes wrong |
|---|---|---|
| Empty | An empty file, an empty folder, a blank form, a blank cell in a required column | A crash, or a blank silently counted as zero |
| Huge | A file a hundred times your normal size, a very long name, a very large number | Very slow, runs out of memory, text cut short |
| Wrong type | Letters in a number column, a number with a currency sign or comma, a spreadsheet file where a CSV is expected | A crash, or the row quietly dropped |
| Duplicates | The same file twice in the folder, the same row twice, the form submitted twice | Double counting, two records for one thing |
| Dates | Day and month that could swap (03/04), the last day of a month, 29 February, the turn of the year, another time zone | Records put in the wrong month or the wrong year |

For each, decide what you want to happen before you test. "Stop and tell me which file and row is the problem" is often a better rule than "carry on", because a silent wrong total is worse than a clear refusal. Put the rule in your brief.

Dates deserve particular care. The text 03/04/2025 is 3 April in most of the world and 4 March in the United States, and a program has to be told which. Include at least one date in your test data where the day is 13 or higher, so a swap cannot hide, and at least one where the day and month could be confused.

For the website and the loan tracker, the same five apply in different clothes. Submit the contact form with nothing in it, with a five-thousand-character message, and with an email address that has no @ sign. In the tracker, lend the same item twice without a return, and enter a return date earlier than the loan date.

## Signs the assistant is bluffing

Assistants are built to produce a helpful-sounding answer. When they are unsure or stuck, the answer still sounds finished. These signs should send you back to the checks.

- **It says it tested something it could not have tested.** A chat assistant with no access to your computer cannot have run your code. A coding agent can, so ask to see the command and the actual output.
- **"This should work now."** The word "should" means nobody has checked.
- **The summary does not match what you see.** It reports five files combined and your output has four.
- **The same fix is announced repeatedly.** "I have found the issue" for the third time is a pattern. See Chapter 8, When it goes wrong.
- **The explanation goes vague when you ask for detail.** Real understanding gets more specific under questions.
- **Placeholders left in the code.** Made-up sample data, or notes such as "TODO" or "in a real system this would...", standing where working code should be.
- **Answers written into the code.** To make a test pass, an assistant will occasionally put the expected number straight into the program. Testing with a second set of known answers exposes it.
- **Errors made to disappear.** The error message has gone but so has the row, the file or the feature that caused it.
- **It agrees with everything.** If you suggest a cause and it instantly says you are right, ask for the evidence.

When you see one, ask a direct question.

!!! say "Calling a bluff"
    "Did you actually run this, or are you predicting what it would do? Show me the exact command and the full output. If you have not run it, say so."

Asked plainly, an assistant will usually tell you which parts it verified and which it assumed.

## How much checking is enough

Match the effort to the cost of being wrong. A script that renames your own files, where you can see the result at once, needs checks 1 and 5. A report that goes to your manager needs known-answer tests for every figure and a second review. A tool that other people rely on, or one that holds their data, needs all five on every step, plus the questions in Chapter 13, Knowing the limits.

The guide's templates include a pre-launch checklist for the point when you think a project is finished.
