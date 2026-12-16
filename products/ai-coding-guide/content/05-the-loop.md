# The loop: how to work with a coding assistant

This guide's method is five steps, repeated many times. This chapter explains each step, shows what a good session looks like, and tells you when to stop and start a fresh one.
{: .lede }

## The five steps

The loop is: brief, plan, build one small step, check, save. You write the brief once per project and agree the plan once per piece of work. Steps 3, 4 and 5 then repeat, often several times in an hour.

| Step | What happens | What you have afterwards |
|---|---|---|
| 1&nbsp;Brief | You describe what you want in writing | A brief the assistant can build from |
| 2&nbsp;Plan | The assistant proposes how to build it, before writing any code | A numbered list of small steps you have agreed |
| 3&nbsp;Build one small step | The assistant builds the next item on the list and nothing else | One change you can try |
| 4&nbsp;Check | You confirm the change does what it should | Evidence that it works, or a clear problem to fix |
| 5&nbsp;Save | You record the working state with a git commit | A point you can always return to |

The order matters most at the end. You check before you save, and you save before you build anything more. That way every saved point is one you know worked.

### Step 1. Brief

The brief is your written description of the project, in seven parts, kept as a file in your project folder so the assistant can read it at the start of every session (each new conversation). Chapter 4, Writing a brief the AI can build from, covers it in full. When your idea of the project changes, change the brief first and then tell the assistant.

### Step 2. Plan

Before any code is written, ask for a plan. An assistant asked to "build it" will start typing at once and make dozens of decisions on your behalf. A plan puts those decisions in front of you while they are still cheap to change.

Prompt 5 in Chapter 12, Prompts you can copy, has the wording: read the brief, write no code yet, and propose a numbered list of small steps, naming the language and libraries and listing any questions.

A library is code written by other people that your project borrows to do a common job, such as reading a spreadsheet file. You do not need to judge the plan as a developer would. Read it as the person who knows the work.

- Does each step end with something you can see or run?
- Does the first step produce something small that works, such as reading one file and printing its row count?
- Does the plan include anything from the "Not included" part of your brief? Ask for it to be removed.
- Are the assistant's questions sensible? Answer them, and add the answers to the brief.
- Is there a tool or service you have never heard of? Ask what it is, whether it costs money, and whether a simpler option exists.

When the plan is right, ask the assistant to save it in the project folder as `plan.md`. A plan that exists only in the conversation is lost when the session ends. The guide's templates include a plan file with a table of steps, a column for how you will check each one, and a place to record decisions.

!!! tip "Ask for the simplest version"
    Assistants tend to propose more than you need. A useful standing question is "What is the simplest version of this plan that still meets the brief?"

### Step 3. Build one small step

Ask for one step from the plan. Say which one, say that it should stop there, and ask how you can check the result. Prompt 9 in Chapter 12, Prompts you can copy, is written for this.

A step is small enough when you can describe it in one sentence, check it in a few minutes, and throw it away without minding if it turns out wrong. For the monthly report script, "read every CSV file in the folder and print how many rows each has" is a good step. A CSV file is a plain-text table, the kind most systems can export. "Build the report" is far too big to be one step.

If your tool is a coding agent, which runs commands on your computer itself, it may ask permission as it goes. Read each request. Chapter 9, Secrets, safety and money, lists the commands to be careful with.

### Step 4. Check

Now find out whether the step did what it claimed. At the least, run it yourself and look at the result. Chapter 7, Checking work you cannot read, gives five checks and when to use each.

If the check fails, tell the assistant exactly what you saw and ask for a fix to that one thing. If two fixes in a row fail, stop and use the way out described in Chapter 8, When it goes wrong.

### Step 5. Save

When the step works, tick it off in the plan file, then save with a git commit. Git is the tool that records versions of your project, and a commit is one saved snapshot with a short message. Chapter 6, Git: your undo button, shows how. Ticking first puts the tick inside the commit, so that going back to a save never loses it.

Then go back to step 3 for the next item.

An app builder may have no git for you to commit to. Use the builder's own version history or checkpoints as your save, find out how to return to an earlier one before you need to, and export a copy of the project regularly if the builder allows it.

## When to start a fresh session

The assistant carries nothing over from one session to the next unless it is written down in the project.

Long sessions also get worse. As a conversation grows, the assistant can lose track of early instructions, mix up old and new versions of a file, or repeat a fix that already failed. Starting again with a clean conversation often solves this.

Start a fresh session when:

- you have finished a piece of the plan and are about to begin a different one
- the assistant forgets a rule you gave it earlier, or contradicts itself
- it has tried to fix the same problem twice without success
- it starts changing things you did not ask it to touch
- your tool warns that the conversation is getting long.

Before you close a session, make sure the next one can pick up the thread.

!!! say "Handing over to the next session"
    "Before we stop: update plan.md to show which steps are done and what comes next. Add a short note of any decisions we made today and anything that is half finished."

Check the work, save it with a commit, and close the session. Open the next one with prompt 4 in Chapter 12, Prompts you can copy, which asks the assistant to read the brief and the plan and say where the project stands before it changes anything.

If the summary is wrong, correct the files before you build anything.

## The project instructions file

Many coding agents and editor assistants (the kind built into a code editor) will read a particular file in your project at the start of every session. Its job is to hold your standing rules, so you do not have to repeat them. The file's name and location depend on the tool, so ask your assistant: "Is there a file in this project that you read automatically at the start of each session? What should it be called?"

If your tool has no such file, keep the rules in a file of your own and begin each session by asking the assistant to read it.

Good standing rules are short and specific to how you want to work. For example:

```text
About this project
- Read brief.md and plan.md before doing anything.
- I am not a developer. Explain things in plain English.

How to work
- Propose a plan and wait for my approval before writing code.
- Do one step at a time, then stop and tell me how to check it.
- Do not add features, tools or libraries I have not agreed to.
- Ask before deleting files or running anything that costs money.
- Tick the step in plan.md, then commit, only when I say
  the step has passed my check.

To run and test
- Run the script with: python report.py
- Run the tests with: python -m pytest
```

A test is a small program that checks your code gives the right answer; Chapter 7, Checking work you cannot read, explains them. The commands shown are examples only, and your assistant will tell you the right ones for your project.

Keep the file to a page. When the assistant does something you dislike twice, add a rule. When a rule stops mattering, delete it. The guide's templates include a project instructions file you can start from.

!!! warn "No secrets in this file"
    The instructions file is read by the assistant and usually saved in git. Never put passwords or keys in it. Chapter 9, Secrets, safety and money, explains where those belong.

## What a good session looks like

Here is an illustrative session on the monthly report script. Your steps and timings will differ.

| Time | What happens |
|---|---|
| 0&nbsp;min | You open a new session and ask the assistant to read the brief and plan and say what comes next. It answers: step 3, totals by branch and category. |
| 3&nbsp;min | You ask for step 3 only. The assistant changes one file and tells you how to run it. |
| 8&nbsp;min | You run the script on your small test folder. The grand total is lower than the figure you worked out by hand. |
| 10&nbsp;min | You give the assistant the expected and actual figures. It finds that rows with a blank Salesperson were being dropped. The brief says a blank there is normal, so you ask for that one thing to be put right. |
| 16&nbsp;min | You run it again. The totals match. You read the assistant's summary of what changed. |
| 18&nbsp;min | The assistant ticks step 3 in the plan file and you commit with the message "Add branch and category totals, blank Salesperson rows kept". |
| 20&nbsp;min | You ask for step 4. |

A mistake appeared, a check caught it within minutes, and the working state was saved.

Before you close any session, make sure that every step you accepted was checked by you before it was saved, and that you could explain to a colleague what was built that day. If you could not, ask the assistant to explain the day's changes in plain English.
