# Git: your undo button

Git records versions of your project so that you can always get back to one that worked. You need about seven commands, and your assistant can run most of them for you.
{: .lede }

## Why you need it

An AI assistant can change twenty files in a minute. Most of the time that is what you asked for. Sometimes it breaks something that worked an hour ago, and you cannot tell which change did it.

Git solves this. It keeps a history of your project as a series of commits. A commit is a snapshot of every tracked file at one moment, with a short message saying what changed. A project folder that git is tracking is called a repository.

With commits in place, you can see exactly what has changed since the last one, throw away changes you do not want, and look at how the project was at any earlier point. This is the "Save" step of the loop from Chapter 5, The loop: how to work with a coding assistant.

Git runs on your own computer and needs no account. Installing it is covered in Chapter 2, Choosing a tool and setting up.

## The commands

You type these in the terminal, the text window where you run commands, with your project folder as the current folder.

| Command | What it does |
|---|---|
| `git init` | Starts tracking the current folder. Run once per project. |
| `git status` | Lists files that are new, changed or deleted since the last commit. Changes nothing. |
| `git add .` | Marks all current changes to go into the next commit. |
| `git commit -m "message"` | Saves the marked changes as a commit. |
| `git log --oneline` | Lists past commits, newest first, one line each. |
| `git diff` | Shows the changed lines that you have not yet added. |
| `git restore` | Discards changes you have not committed. |

`git status`, `git log` and `git diff` only look. You can run them as often as you like without risk.

### Setting up once

In a new project folder, run:

```bash
git init
```

The first time you use git on a computer, it needs a name and email address to label your commits. They are stored on your machine and travel with the commits if you later publish them.

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

### Saving a working state

After a step has passed your check:

```bash
git status
git add .
git commit -m "Add category totals to the summary"
```

Read the output of `git status` before you add. It is your chance to notice a file that should not be there, such as one holding a password. The full stop in `git add .` means "everything in this folder and below".

### Seeing what changed

```bash
git diff
git log --oneline
```

`git diff` shows removed lines with a minus sign and added lines with a plus sign. It does not show brand-new files; `git status` lists those. You do not need to understand the code to get value from a diff. You can see how many files were touched and whether they are the ones you expected. If the output fills the screen and stops, press `q` to leave it.

`git log --oneline` gives each commit a short code of letters and numbers followed by its message. The code is how you refer to that commit later.

### Going back

To throw away every change since the last commit:

```bash
git status
git restore .
```

To throw away the changes in one file only, name it:

```bash
git restore report.py
```

!!! warn "Restore cannot be undone"
    `git restore` permanently discards uncommitted changes. Run `git status` first and read the list. If there is anything in it you might want, commit it or copy the file somewhere else before you restore.

Two details catch people out. First, `git restore .` leaves brand-new files alone, because git was never tracking them. `git status` lists them as untracked, and you can delete them by hand if you do not want them. Second, if you had already run `git add`, the changes are listed under "Changes to be committed" and a plain restore will not remove them. Unmark them first, then restore:

```bash
git restore --staged .
git restore .
```

To reverse a step you have already committed, the safe command is `git revert`. It adds a new commit that undoes the last one and keeps the history intact:

```bash
git revert --no-edit HEAD
```

`HEAD` is git's name for the most recent commit. For anything further back, describe what you want to your assistant in plain words, such as "return the project to how it was at commit a1b2c3d, without losing the history", and ask it to explain the commands before running them.

## Branches, if you want them

A branch is a separate line of commits, useful for trying something risky without disturbing the working version. It is optional. Many small projects never need one.

```bash
git switch -c try-new-layout
```

This creates a branch called `try-new-layout` and moves you onto it. Work and commit as usual. To return to your main line, switch back. The main branch is usually called `main` or `master`; `git branch` lists the names.

```bash
git switch main
```

If the experiment worked, `git merge try-new-layout` brings its commits into the main line. If it did not, leave the branch where it is. An unused branch does no harm.

## Letting the assistant run git

A coding agent, the kind of tool that runs commands in your project folder, can run all of these for you. That is fine, and often convenient, with three rules.

- **You decide when to commit.** The assistant commits after you have checked the step, and only then.
- **You can still do it yourself.** Run `git status` and `git log --oneline` by hand now and then, so you know where things stand.
- **Some commands need your explicit approval.** The ones below can destroy work.

| Command | Why to be careful |
|---|---|
| `git reset --hard` | Discards uncommitted work and can remove commits from the history |
| `git clean` | Deletes untracked files permanently |
| `git push --force` | Overwrites the history on your remote copy |
| `git branch -D` | Deletes a branch even if its commits exist nowhere else |

If the assistant proposes one of these, ask what it will do, what could be lost, and whether a gentler command would work. Usually one will.

!!! say "A standing rule for git"
    "Commit only when I tell you a step has passed. Never run git reset --hard, git clean, git push --force or git branch -D without explaining why and waiting for my yes."

## Commit messages

A commit message is a note to yourself in three months. Write what changed, in plain words, in one line.

| Weak | Better |
|---|---|
| `update` | `Add category totals to the summary sheet` |
| `fix` | `Fix amounts with commas being read as text` |
| `more changes` | `Contact form: show an error when email is blank` |

If you cannot describe a commit in one line, the step was probably too big. Your assistant can draft messages. Read them, because it sometimes describes what it meant to do when the change itself did something different.

## A remote copy as backup

Everything so far lives on one computer. If the disk fails, the history goes with it. A remote is a copy of your repository on a hosting service; GitHub is one well-known example. Sending your commits there is called pushing.

Create an empty repository on the service, set it to private, and copy the address it gives you. Then, once:

```bash
git remote add origin ADDRESS-FROM-THE-SERVICE
git push -u origin main
```

Replace `main` with your branch name if it differs. After that, a plain `git push` sends new commits. The first push will ask you to prove who you are, and the sign-in method varies by service and operating system, so ask your assistant for the exact steps.

!!! warn "Private does not mean yours alone"
    A private repository still sits on another company's servers. If the project belongs to your employer or contains their data, check their rules before you push it anywhere. Chapter 9, Secrets, safety and money, covers this.

A remote backs up what you have committed and pushed. It does not back up files that git is told to ignore, or data stored in a database (an organised store of records). Those need their own backup.

## What not to commit

Some files should never go into git. You list them in a file called `.gitignore` in the project folder, one name or pattern per line, and git then leaves them out.

- **Secrets.** Passwords and API keys, which are long passwords that let your program use an online service. They usually live in a file called `.env`.
- **Real data.** Customer lists, exports with personal details, anything confidential.
- **Downloaded libraries.** Folders of other people's code that can be downloaded again, such as `node_modules` or `.venv`.
- **Generated files.** Output your program creates, such as finished reports and log files.

A small `.gitignore` might look like this:

```text
.env
.venv/
node_modules/
data/
output/
```

Ask your assistant to create a `.gitignore` suited to your project before your first commit, and read it.

!!! warn "If a secret has been committed"
    Adding a file to `.gitignore` later does not remove it from earlier commits. Deleting it and committing again does not either: the old version stays in the history. Treat a committed secret as leaked. Go to the service that issued it, cancel it and create a new one. Chapter 9 explains the steps.
