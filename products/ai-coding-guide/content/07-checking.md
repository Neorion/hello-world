# Checking work you cannot read

You can gather good evidence that code works without reading it, for the cases you test. You have to know what the right result looks like and test for it on purpose. This chapter gives you five checks, the inputs that break most programs, and the signs that an assistant is claiming more than it has done.
{: .lede }

## The five checks

An assistant will tell you the work is finished and correct in the same confident tone whether or not it is. The five checks below give you evidence of your own.

Running it yourself (check 1) and reading the summary of what changed (check 5) take a minute or two and belong in every turn of the loop. Use the other three in proportion to what a mistake would cost.

### Check 1. Run it yourself

Run the program on your own computer and look at what comes out. Do not accept the assistant's report that it ran. Ask for the exact command, type it, and watch.

For a script, open the output file and look at it properly: the right columns, a sensible number of rows, figures of a believable size. For a website or app, use it the way a real person would. Click every button, fill in every form, press the back button, try it on a phone.

### Check 2. Test it against answers you already know

This check needs no knowledge of code at all. Give the program an input for which you already know the correct output, and compare.

You already hold known answers: last month's report that you built by hand, or a calculation you can do on paper. The later section on known-answer testing shows how to set this up for the monthly report script.

### Check 3. Ask for a plain-English explanation

Ask the assistant to describe what the code does, step by step, in words, including every rule it applies, every case it skips and every assumption that is not in the brief. Prompt 17 in Chapter 12, Prompts you can copy, has the wording. You are comparing its account against your understanding of the job.

Read the answer slowly. The useful finds are sentences such as "rows with no date are skipped" or "amounts are rounded to whole numbers". Each one is a decision the assistant made for you. Decide whether you agree, and put the ruling in your brief.

An explanation describes what the assistant believes the code does. It can be wrong, which is why this check sits alongside checks 1 and 2 and does not replace them.

### Check 4. Get a second review in a fresh session

An assistant reviewing its own work in the same conversation tends to agree with itself. A new session, meaning a new conversation, has no memory of the choices already made and reads the code cold. Prompt 18 in Chapter 12, Prompts you can copy, asks it to compare the code with the brief and to list wrong results, crashes and anything unsafe, most serious first, without changing anything.

Some items on the list will be real, some matters of taste, and some mistaken. Take the serious ones back to your working session one at a time, and for each ask for a small test that shows the problem before anything is changed.

### Check 5. Read the summary of what changed

After each step, ask for a list of every file created, changed or deleted, with a sentence on each, which is prompt 19 in Chapter 12, Prompts you can copy. Then compare the answer with the record kept by git, the tool that saves versions of your project (see Chapter 6, Git: your undo button).

Run `git status -u` yourself. It lists what is new or altered since your last commit, which is your last saved snapshot, and the `-u` makes it show each new file where plain `git status` would show a new folder as one line. The two lists should match. Look for files changed that have nothing to do with the step, files deleted, and far more change than the step should have needed. Any of these is a reason to ask questions before you save.

## Known-answer testing for the report script

Take the monthly report script, which combines a folder of CSV exports (plain-text tables) into one summary. Your columns will differ from this example, but the method carries over.

Make a folder called `test-data` with three tiny files that you write yourself. Keep them small enough to add up in your head. Type the 1,200.00 inside double quotes, as `"1,200.00"`, or make the files in a spreadsheet program and save them as CSV. In a CSV file an unquoted comma starts a new column.

| File | Rows | Amounts | Total |
|---|---|---|---|
| `north.csv` | 3 | 100.00, 250.50, 49.50 | 400.00 |
| `south.csv` | 2 | 1,200.00 and a refund of -200.00 | 1,000.00 |
| `west.csv` | 0 | Header line only | 0.00 |

Before you run anything, write down what the summary must show: 5 rows read, three files listed, a grand total of 1,400.00.

Each file sets a trap: cents that must add up exactly, a comma inside a number, a negative amount, an empty file. If the script reports a total of 1,800.00, it has treated the refund as positive. If it reports 200.00 or stops with an error, it could not read the number with the comma. If `west.csv` is missing from the summary, the script drops empty files, and you need to decide whether that is what you want.

Then add the second kind of known answer: real history. Copy the exports from a month you have already reported by hand into a separate folder, run the script on them yourself, and compare every figure with the report you made. A difference means one of the two is wrong, and sometimes it is the old manual report.

!!! tip "Write the expected answer first"
    Decide the correct result before you see the program's output. If you look first, a plausible wrong number is easy to accept.

!!! warn "Spreadsheet programs change CSV files"
    Opening a CSV file in a spreadsheet program and saving it again can alter the data. Leading zeros vanish from codes, long numbers are rounded, and dates may be rewritten in another format. Keep the original exports untouched, open copies, and use a text editor when you need to see exactly what a file holds. Accented letters that turn into odd symbols point to a mismatch in encoding, the way characters are stored, which your assistant can fix if you describe what you see.

## Automated tests, explained simply

An automated test is a small piece of code that runs your program with a fixed input and compares the result with an expected answer. It reports pass or fail. A project can have dozens of them, and one command runs them all in seconds.

Their value is repetition. If the assistant changes something next week and the totals quietly break, a test that reruns your check after every change catches it.

You do not write the test code. You supply the known answers, and the assistant turns them into tests.

!!! say "Turning known answers into tests"
    "Write automated tests using the files in test-data. The expected results are: 5 rows read, north total 400.00, south total 1,000.00, west total 0.00, grand total 1,400.00. Show me the command that runs the tests, and do not change the script itself in this step."

Run the command yourself, and ask for the tests to be listed in plain English so you know what is covered. Keep these cautions in mind.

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

For each, decide what you want to happen before you test. "Stop and tell me which file and row is the problem" is often a better rule than "carry on", because a silent wrong total does more harm than a clear refusal. Put the rule in your brief.

Dates deserve particular care. The text 03/04/2025 is 3 April in most of the world and 4 March in the United States, and a program has to be told which. Include at least one date in your test data where the day is 13 or higher, so a swap cannot hide, and at least one where the day and month could be confused.

The same five apply to the website and the loan tracker. Submit the contact form with nothing in it, with a five-thousand-character message, and with an email address that has no @ sign. In the tracker, lend the same item twice without a return, and enter a return date earlier than the loan date.

## Signs the assistant is bluffing

Assistants are built to produce a helpful-sounding answer. When they are unsure or stuck, the answer still sounds finished. These signs should send you back to the checks.

- **It says it tested something it could not have tested.** A chat assistant, which works only in a chat window, cannot have run your code on your computer. A coding agent, which runs commands itself, can, so ask to see the command and the actual output.
- **"This should work now."** Read "should" as a sign that nobody has checked.
- **Placeholders left in the code.** Made-up sample data, or notes such as "to do later" or "in a real system this would...", standing where working code should be.
- **Answers written into the code.** To make a test pass, an assistant will occasionally put the expected number straight into the program. Testing with a second set of known answers exposes it.
- **Errors made to disappear.** The error message has gone but so has the row, the file or the feature that caused it.

When you see one, ask directly whether the assistant ran the code or is predicting what it would do, and ask for the exact command and the full output. Prompt 27 in Chapter 12, Prompts you can copy, helps when you cannot tell how far to trust an answer.

## How much checking is enough

Match the effort to the cost of being wrong. A script that renames your own files, where you can see the result at once, needs checks 1 and 5, run on a copy of the folder first. A report that goes to your manager needs known-answer tests for every figure and a second review. A tool that other people rely on, or one that holds their data, needs all five on every step, plus the questions in Chapter 13, Knowing the limits.
