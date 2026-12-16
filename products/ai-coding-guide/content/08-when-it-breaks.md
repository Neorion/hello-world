# When it goes wrong

Things will break. That is normal in all software work, and most breakages are fixed in minutes if you give the assistant the right information. This chapter covers how to read an error, what to paste, and how to get out when the fixing stops making progress.
{: .lede }

## Reading an error message

An error message is the program telling you where it stopped and why. It looks hostile and is usually the most useful thing on the screen. You do not need to understand all of it. You need to find three things: what kind of error, in which file, on which line.

Here is a typical one from a Python script.

```text
Traceback (most recent call last):
  File "report.py", line 42, in <module>
    total = total + float(row["amount"])
ValueError: could not convert string to float: '1,200.00'
```

Read it from the bottom up.

- **The last line is the actual error.** The program tried to turn the text `1,200.00` into a number and could not, because of the comma.
- **The lines above say where.** The file is `report.py` and the line is 42. The text beneath shows the line of code that was running.
- **Longer messages list several files.** This list is called a traceback or stack trace: the chain of steps that led to the failure. Look for the names of your own files among them. Lines that mention folders of installed libraries (other people's code your project uses) are seldom where the fault lies.

Other languages lay this out differently, and some put the important line first. The same three questions apply.

### Errors you will meet often

| The message mentions | Plain meaning | Usual cause |
|---|---|---|
| No such file or directory, file not found | The program looked for a file that is not there | Wrong folder, misspelt name, or the command was run from a different folder |
| Module not found, cannot find module | A library the code needs is not installed | The install step was skipped, or it was installed somewhere else |
| Command not found, not recognised | The terminal does not know that command | The tool is not installed, or the terminal needs reopening after an install |
| Permission denied | The program is not allowed to read or write there | A file open in another program, or a protected folder |
| Syntax error | The code itself is malformed | A slip in the last edit |
| Address already in use | Another program is already using that port, a numbered connection point on your computer | An earlier copy of your app is still running |
| Key error, undefined, is not defined | The code asked for something that does not exist | A column or field name that differs from what the code expects |

Some failures produce no message at all: the program runs and the answer is wrong, or a page loads and a button does nothing. These need a different kind of report, covered below.

## What to paste

The assistant cannot see your screen. The quality of its fix depends on what you give it. Paste the facts and keep your own diagnosis out unless you are sure.

- [ ] The exact command you ran, or the exact thing you clicked.
- [ ] The full error message, copied as text from first line to last.
- [ ] What you expected to happen.
- [ ] What happened instead.
- [ ] What changed since it last worked.

Copy the whole error. People tend to paste only the last line or to retype it from memory, and the detail that mattered is lost. If the output is hundreds of lines long, paste the first twenty and the last forty and say that you trimmed it.

!!! warn "Check before you paste"
    Error messages and log files can contain passwords, keys, customer names and email addresses. Read what you are about to paste and replace anything sensitive with a placeholder such as `REMOVED`. Chapter 9, Secrets, safety and money, explains why.

!!! say "Reporting an error"
    "I ran `python report.py` in the project folder. I expected a summary file in the output folder. It stopped with the error below and no file was created. It worked before the last step, which added category totals. Explain what the error means and what you think the cause is before you change anything."

For a wrong result with no error, give one specific case.

!!! say "Reporting a wrong result"
    "The script runs without errors but the total for the south file is wrong. The file has two rows, 1,200.00 and -200.00, so the total should be 1,000.00. The summary shows 1,400.00. Do not change anything yet. Tell me how the script handles negative amounts."

For a problem you can only see, such as a page laid out wrongly, describe which page, which part of it and which device or browser. Many tools accept a screenshot. If the problem is in a web page, ask the assistant how to open the browser's developer console, a panel that lists errors from the page, and paste what it shows.

### Ask for the cause before the fix

An assistant asked to "fix it" will often change something plausible straight away. If its guess is wrong, you now have the original fault plus a new change. Asking for the cause first costs one extra message and prevents a good share of bad fixes.

When the cause is unclear, ask the assistant to find out. It can add temporary lines that print what the program is doing at each stage, so the next run shows where the values go wrong. This is ordinary practice among developers. Ask for those lines to be removed once the fault is found.

## The fix loop that goes nowhere

Sooner or later you will be here: the assistant says it has found the problem, you run it, and it still fails. It apologises, tries again, and the result is the same error or a new one. An hour passes.

Learn the signs.

- The same error comes back after a fix that was described as certain.
- Each fix touches more files than the last.
- Things that used to work have stopped working.
- The assistant returns to an approach it already tried.
- You no longer know what state the project is in.

Set yourself a rule: after two failed fixes for the same problem, stop asking for a third. Further attempts in the same conversation tend to get worse, because the conversation is now full of wrong theories and half-applied changes. Use one of the four exits below, roughly in this order.

### Exit 1. Go back to the last save

This is why you commit after every working step. A commit is a saved snapshot in git, the version tool from Chapter 6, Git: your undo button. Returning to the last one puts the project back in a state you know worked.

```bash
git status
git restore .
```

Read the `git status` list first, because restore permanently discards the uncommitted changes it shows. Chapter 6 covers the details, including new files, which restore leaves in place.

You lose the broken step and all the attempted fixes. That is usually less than an hour's work and often less than ten minutes.

### Exit 2. Take a smaller step

If the step failed once, a second identical attempt will probably fail too. Cut it in half. In place of "add category totals and write them to the spreadsheet", ask only for the totals to be printed on screen. When that works, save it, then ask for the next piece.

A smaller step also tells you where the difficulty is. If printing the totals works and writing the spreadsheet fails, you have found the real problem.

### Exit 3. Start a fresh session

Close the conversation and open a new one. Give it the brief, the plan and a short, neutral account of the problem: what you want, what happens, and the error. Leave out the previous session's theories. A new session often sees at once what the old one kept walking past.

### Exit 4. Try a different approach

Some problems persist because the chosen route is a poor one: an awkward library, a service that does not do what the assistant assumed, a design that is more complicated than the job needs.

!!! say "Asking for another route"
    "We have tried twice to fix this and it still fails. Stop trying to repair the current approach. Give me two or three different ways to achieve the same result, with the simplest first, and say what each would cost in time and complexity."

Also ask yourself whether you need the feature at all. Dropping it, or doing that one part by hand, is a legitimate answer for a small tool.

## Common failure patterns

Most trouble falls into a short list. Knowing the pattern tells you which response to reach for.

| Pattern | What it looks like | What to do |
|---|---|---|
| Wrong place | "File not found" or "command not found" when everything looks right | Check which folder the terminal is in, and ask the assistant how to confirm it |
| Missing or mismatched library | "Module not found", or an error mentioning a version | Ask what needs installing and how to check what is installed |
| Invented feature | The code calls a function or option that does not exist, and the error says so | Tell the assistant the exact error and ask it to check the library's documentation before trying again |
| Out-of-date instructions | The steps for an outside service do not match what you see on its website | Describe what you see on screen and ask the assistant to work from that |
| Whack-a-mole | Each fix breaks something else | Go back to the last save, then take smaller steps with a test for each |
| Scope creep | The assistant rewrites or "improves" things you did not mention | Restore, then repeat the request with "change nothing else" |
| Hidden error | The message disappears, and so does part of the output | Ask whether any errors are being caught and ignored, and ask for them to be shown |
| Lost thread | In a long session it forgets rules or undoes earlier decisions | Start a fresh session, as described in Chapter 5, The loop: how to work with a coding assistant |
| Works here, fails there | Fine on your computer, broken on a colleague's or online | Something differs between the two places: files, settings or installed versions. See Chapter 10, Putting it online |

An invented feature deserves a note. Assistants sometimes write code that uses a function a library never had, or had in an older version. The assistant is not being careless in the human sense; it is producing what looks likely. The program's own error message is the reliable witness, so paste it exactly.

## When to stop

If you have used all four exits and the same piece still will not work, the project may have reached something that is hard, and not only hard for you. Write down what you were trying to do, what you tried and the errors you saw, and save the project as it stands.

Then take the notes to someone who builds software for a living. An hour of a developer's time on a well-described problem often goes a long way. Chapter 13, Knowing the limits, covers when to bring in a professional and how to hand a project over.
