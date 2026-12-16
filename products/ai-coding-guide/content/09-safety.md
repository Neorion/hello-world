# Secrets, safety and money

A small tool can still leak a password, delete the wrong folder, run up a bill or break a rule at work. This chapter covers the habits that prevent those outcomes. It is general guidance and is not legal advice. Where the law or your contract is involved, check with someone qualified.
{: .lede }

## Secrets

A secret is anything that proves your program has the right to do something: a password, a database login, or an API key. An API is a way for one program to talk to another over the internet, and an API key is the long password a service gives you so your program can use it. Anyone who holds the key can act as you and spend your money.

### Where secrets live

Secrets stay out of your code. The usual method is an environment variable: a named value held outside the program, which the program reads when it runs. During development, these are commonly kept in a file called `.env` in the project folder, with one name and value per line.

```text
MAIL_API_KEY=paste-the-real-key-here
```

The code then asks for the value by name. In Python it looks like this:

```python
import os

api_key = os.environ["MAIL_API_KEY"]
```

The code contains the name only, so it can be shared or saved without exposing the key. How a `.env` file gets loaded differs by language and tool, so ask your assistant to set it up and to explain what it did. When the project goes online, the hosting service has its own settings page for these values; see Chapter 10, Putting it online.

### Four rules

- **Never in the code.** If you see a key written inside a code file, ask the assistant to move it to an environment variable.
- **Never in git.** Git is the version tool from Chapter 6, Git: your undo button. Add `.env` to your `.gitignore` file before the first commit, so it is never saved into the project's history.
- **Never in the chat.** Do not paste a key or password into a conversation with an assistant. What you type is sent to the provider's servers and may be stored. Put the value in the `.env` file yourself, by hand.
- **Never in a screenshot, email or shared document.** Keys spread by being copied to convenient places.

A coding agent is the kind of tool that works inside your project folder and runs commands itself. It can usually read any file in that folder, including `.env`. Take the cautious view and assume that anything it can read may be sent to the provider. Some tools let you exclude files; ask yours how. In development, use test keys or keys with low limits where the service offers them, and keep the keys for anything important out of folders an agent works in.

!!! tip "Give each key as little power as possible"
    Many services let you create a key that can do only one thing, such as send email but not read it. Create a separate key for each project, so cancelling one does not break the others.

### If a secret leaks

Suppose you pasted a key into the chat, committed it, or pushed it to a hosting service. Act at once, in this order.

1. Sign in to the service that issued the key and cancel it. This may be called revoking or deleting.
2. Create a new key and put it in your `.env` file.
3. Check the service's usage page and your bill for activity you do not recognise.
4. Only then tidy up the place where it leaked.

Deleting the key from a file does not make it safe again, because earlier versions remain in git's history and in the chat log. Cancelling the key is the only fix that counts.

## Permissions for coding agents

A coding agent acts on your computer with your permissions. It can create, change and delete files, install software and run commands. Most agents ask before they act, and most can be set to ask less often.

Start with the strictest setting, where the agent asks before every command and every file change. Read each request. If you do not understand one, say so before you approve it.

!!! say "Before approving a command"
    "Before I approve that: what does this command do, which files or systems does it touch, and can it be undone?"

Be wary of any mode that approves everything automatically. It is offered for convenience and removes the one moment where you can catch a mistake. If you want to use it, ask your assistant about running the agent in an isolated environment, one that cannot reach the rest of your computer.

### Commands to be careful with

Pause on anything in this table. None is forbidden, and each needs a clear reason.

| What you see | What it does | Why to pause |
|---|---|---|
| `rm -rf`, `del`, `rmdir`, `Remove-Item -Recurse` | Deletes files and folders | No recycle bin. One wrong path can remove far more than intended |
| `git reset --hard`, `git clean`, `git push --force` | Discards work or rewrites history | Can destroy changes you have not saved elsewhere |
| `sudo`, or "run as administrator" | Runs with full control of the computer | Removes the usual protections |
| A download piped straight into `sh` or `bash` | Fetches a script from the internet and runs it at once | You are running code nobody has looked at |
| Install commands such as `pip install` or `npm install` | Downloads other people's code | A misspelt or invented package name can fetch something malicious |
| `DROP`, `DELETE`, `TRUNCATE`, or "reset the database" | Removes stored records | Fine on test data, serious on real data |
| Commands that deploy, publish or send | Puts something in front of other people | Hard to take back |
| Any path outside your project folder | Reaches into the rest of your computer | The agent should have no need to |

A package is a library of other people's code delivered by an installer. When the assistant wants to add one you have not heard of, ask what it is for, whether it is widely used, and whether the job can be done without it.

Three habits limit the damage of any mistake.

- **Work on copies.** Never point a new tool at the only copy of anything. Copy the real exports into a working folder and leave the originals alone.
- **Commit before risky steps.** With a saved state, a bad change is one command away from undone.
- **Keep the agent in the project folder.** Do not open it in your home folder, your documents folder or a shared drive.

!!! warn "Instructions hidden in content"
    An agent that reads web pages, emails or documents can be misled by text inside them that is written to look like instructions. Be careful about asking an agent to read material from sources you do not trust while it also has the power to run commands or reach your accounts.

## Personal data and privacy

Personal data is information about an identifiable person: names, email addresses, phone numbers, addresses, staff records, anything a customer typed into a form. Two of this guide's three projects handle it. The website's contact form collects it, and the equipment loan tracker stores who borrowed what.

Many countries have privacy laws that set out what you may collect, how you must protect it and what you must tell people. The rules differ by country and sometimes by the size and type of organisation. If your tool will hold other people's personal data, find out which rules apply to you, and ask whoever handles privacy in your organisation.

Some cautious defaults hold nearly everywhere.

- **Build and test with made-up data.** Ask the assistant to generate realistic fake records. Real customer data should not be pasted into a chat or left in a folder an agent can read.
- **Know where your words go.** What you send to an AI tool is processed on the provider's servers. Read the provider's settings and terms for how long it is kept and whether it is used to improve their systems. Business plans and personal plans often differ.
- **Collect the minimum.** If the contact form needs a name, an email and a message, do not ask for a phone number or date of birth.
- **Limit who can see it.** Put real data behind a login, and do not send it by email as an attachment.
- **Decide how long you keep it.** Delete records you no longer need.
- **Keep it out of git.** Real data files belong in `.gitignore`.

Health, financial, identity and children's data carry stricter duties. Chapter 13, Knowing the limits, explains why these are cases for a professional.

## Money

Three things can cost you money: the AI tool itself, the services your project uses, and mistakes.

Some services charge by use: each email sent, each request made, each hour a server runs. A bug that repeats a request in a loop, a leaked key, or a server left running can produce a bill out of proportion to the size of your project. Chapter 2, Choosing a tool and setting up, explains how pricing generally works.

- [ ] Before signing up to any service, ask the assistant whether it has a cost, and confirm on the service's own pricing page.
- [ ] Set a spending limit or budget alert wherever one is offered.
- [ ] Find out whether the limit is a hard stop or only a warning email. Many are warnings only.
- [ ] Prefer prepaid credit where it is available, so the most you can lose is what you loaded.
- [ ] Know where the usage page is, and look at it in the first days after you start.
- [ ] Check what happens when a free allowance or trial runs out.
- [ ] When a project ends, delete its keys, stop its servers and cancel its subscriptions.

If your AI tool charges by use, long sessions and large projects cost more. Coding agents can work through a lot of usage quickly when left to run. Set a limit on that account too.

!!! warn "Ask before anything is created in your name"
    A coding agent may be able to create paid resources if you have signed it in to a service. Make it a standing rule in your project instructions file that it asks before creating, upgrading or enabling anything that costs money.

## Licences

Almost every project built with an assistant uses libraries written by others. Each comes with a licence, the terms under which you may use it. Most are generous. A few carry conditions that matter if you share or sell what you build.

| Kind of licence | Well-known examples | In broad terms |
|---|---|---|
| Permissive | MIT, BSD, Apache 2.0 | Use is allowed, including commercially, provided you keep the copyright and licence notices |
| Copyleft | GPL, AGPL | Use is allowed, with a duty to share your own source code under the same terms in some circumstances, mainly when you distribute the software, and under the AGPL when people use it over a network |
| No licence stated | | No permission has been given. Treat it as not usable until you find out |

This table is a simplification. The licence text itself is what counts.

For a script that runs only on your own computer, licences rarely cause trouble. They matter once you hand software to customers, publish it or sell it. Before that point:

- ask the assistant to list every library the project uses and the licence of each
- confirm the answers against each library's own licence file, because assistants sometimes get this wrong
- remember that fonts, icons, images and templates have licences as well, and "found online" is not a licence
- get proper advice if anything is copyleft, unlicensed or unclear and you plan to distribute or sell.

Code written by an assistant raises two further questions. It can occasionally reproduce existing code closely, and the law on who owns AI-generated material is unsettled and differs between countries. Read your tool's terms on ownership of output. For a small internal tool the practical risk is usually low. For a product you intend to sell, take advice first.

## Your employer's rules

If you are building something for work, on work time or with work data, your employer's rules apply before any advice in this guide. Getting this wrong can be a disciplinary matter even when nothing leaks.

Find out, and preferably get the answers in writing:

- [ ] Is there a policy on AI tools? Which tools are approved, and on which kind of account?
- [ ] What may be put into them? Many organisations forbid customer data, source code, financial figures or confidential documents.
- [ ] Am I allowed to install software or run my own scripts on a work computer?
- [ ] May I connect a tool to company systems, such as a shared drive, a database or the email system?
- [ ] Who needs to know about a tool that colleagues will rely on?
- [ ] Who owns what I build?

Until you have a clear yes, do not paste company code, customer records, credentials or internal documents into any AI tool, and do not use a personal account for company material. If a tool is not on the approved list, assume the answer is no and ask.

On ownership, employment contracts commonly give the employer rights over work made in the course of your job, and sometimes over work made with their equipment or information. If you hope to keep or sell what you build, read your contract and take advice before you start.

Tell your IT or security team early. A small tool that people come to depend on, built without anyone's knowledge, becomes a problem on the day it breaks or its builder leaves. Projects that are known about get help with backups, access and data protection.

## Before you start any project

- [ ] Secrets are in `.env`, and `.env` is in `.gitignore`.
- [ ] The agent asks before running commands, and I read what it asks.
- [ ] I am working on copies, with made-up data where possible.
- [ ] Every paid service has a spending limit or alert.
- [ ] I know what personal data the project touches and which rules apply.
- [ ] If this is for work, I have checked what is allowed.

The guide's templates include a pre-launch checklist that repeats these points alongside the checks from Chapter 7, Checking work you cannot read.
