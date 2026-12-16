# What AI coding tools can and cannot do

An AI coding assistant is a fast, well-read helper that knows nothing about your project beyond what it is shown, and that can be wrong while sounding certain. This chapter explains what follows from each of those facts and what a non-developer can realistically build.
{: .lede }

## A working picture

You do not need to know how these tools work inside. You need a picture that predicts how they behave.

Think of a contractor who has read an enormous amount of code and writing about code, types faster than anyone you have met, and never gets tired. This contractor also arrives at every job with no recollection of the last visit, and gives right and wrong answers in the same assured voice.

Each of those three properties changes how you should work.

### Fast and well read

The assistant was trained on a very large body of public text and code. Common tasks appear in that material many times over: reading a spreadsheet file, laying out a web page, storing records, sending an email. For work like this it can produce a working program in minutes.

Two things follow.

- **Ordinary tasks go best.** The closer your project is to something many people have built before, the better the result is likely to be. An unusual file format, an obscure piece of equipment or a system only your organisation uses will need more explanation from you and more checking.
- **Its knowledge has a date.** Training stops at a point in time. The assistant may not know about recent changes to the tools it is using, and may write code in a style that has since been replaced. Some assistants can search the web or read documentation to make up for this, and some cannot.

### It only knows what it is shown

The assistant does not know your business, your files or what you decided last week. Within one session, meaning one continuous conversation, it works from three things: what you have typed, the files it has been given or has opened, and the results of any commands it has run. A command is a typed instruction to the computer, such as one that runs your program.

Start a new session and all of that is gone, unless it was written down somewhere the assistant will read again.

There is also a limit to how much the assistant can hold in view at once. In a long session, details from the beginning can drop out or be shortened into a summary. You will notice this when it forgets a rule you gave an hour ago.

In practice this means:

- **Say what seems obvious.** You know that your financial year starts in July and that "the Henderson file" is a spreadsheet. The assistant does not.
- **Write down what matters.** A written brief and a short file of standing rules give every new session the same starting point. Chapter 4, Writing a brief the AI can build from, covers the first. Chapter 5, The loop: how to work with a coding assistant, covers the second.
- **Prefer short sessions.** One task per session keeps the important details in view.

### It can be confidently wrong

The assistant produces the response that best fits everything it has learned and everything in front of it. Most of the time that response is correct. When it is wrong, the tone does not change. There is no hesitation to warn you.

The errors come in a few recognisable forms.

- It misunderstands what you asked for and builds something slightly different.
- It writes a program that runs without complaint and produces wrong numbers.
- It uses a feature that does not exist. This happens most with libraries, which are ready-made pieces of code written by other people that your program borrows.
- It reports that something is tested or finished when it is not.
- It repairs one problem and quietly breaks something that used to work.

This is not dishonesty in the human sense. The assistant has no dependable sense of where its own knowledge runs out. The practical answer is to rely on evidence you can see for yourself. Chapter 7, Checking work you cannot read, gives you five checks that work without reading the code.

!!! warn "Running without errors proves very little"
    A script can finish with no error message and still have added up the wrong column. The useful evidence is a comparison against answers you already know, such as last month's totals that you worked out by hand.

## What they do well and badly

| Usually strong | Usually weak |
|---|---|
| Writing a first version of a common kind of program | Knowing what you meant but did not say |
| Explaining code or an error message in plain English | Judging whether its own work is correct |
| Converting data from one format to another | Keeping a large project consistent over many sessions |
| Making a clearly described change to existing code | Recent or little-used tools and services |
| Suggesting a plan and listing questions to answer first | Security, unless you ask about it directly |
| Doing dull, repetitive edits without losing patience | Stopping when the right move is to ask you |

The right-hand column shows where your attention needs to go.

## What is realistic for you

The three projects used throughout this guide show the range a careful non-developer can reach.

1. **A monthly report script.** A script is a small program that does one job when you run it. This one combines a folder of CSV exports, which are plain spreadsheet-style files, into one summary spreadsheet.
2. **A one-page website for a small business** with a contact form.
3. **An equipment loan tracker.** A small internal web app, meaning one used through a browser, with a login and a database, which is an organised store of records.

They get harder in that order, and they share four features:

- You can describe exactly what goes in and what should come out.
- You can tell whether the result is right.
- Few people use the tool, and you know who they are.
- A mistake is visible and cheap to put right.

A project with all four is a good candidate.

### What is not realistic

Some work should not be attempted this way without a professional involved: taking payments yourself, storing sensitive personal or health data, anything related to safety, and systems that many people depend on. Chapter 13, Knowing the limits, explains why and how to hand a project over.

Other work is simply too large for a first attempt:

- A product with many features and many kinds of user.
- A mobile app for public app stores, which adds review processes and extra tooling.
- Anything that must connect to several other systems you do not control.
- Any task where you could not tell a right answer from a wrong one.

### What it will cost you in time

Expect a first project to take longer than the demonstrations you have seen suggest. Allow an evening for setting up. Most of the hours after that go on deciding what you want and on checking what was built, and comparatively few go on the building itself.

## Your part of the work

The assistant writes the code. The parts it cannot do are yours.

| Your job | Where the guide covers it |
|---|---|
| Deciding what the tool must do | Chapter 4, Writing a brief the AI can build from |
| Keeping the work in small steps | Chapter 5, The loop: how to work with a coding assistant |
| Keeping save points to go back to | Chapter 6, Git: your undo button |
| Confirming the result is correct | Chapter 7, Checking work you cannot read |
| Protecting passwords, data and money | Chapter 9, Secrets, safety and money |

None of these requires you to write code. They do require some vocabulary, so that you can follow what the assistant tells you and ask for what you want. Chapter 3, The words you need, supplies it. Before that, Chapter 2, Choosing a tool and setting up, helps you pick a tool and get it installed.
