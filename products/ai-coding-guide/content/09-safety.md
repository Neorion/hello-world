# Secrets, safety and money

A small tool can still leak a password, delete the wrong folder, run up a bill or break a rule at work. This chapter covers the habits that make those outcomes unlikely. It is general guidance and is not legal advice. Where the law or your contract is involved, check with someone qualified.
{: .lede }

## Secrets

A secret is anything that proves your program has the right to do something: a password, the login for a database (a store of records), or an API key. An API is a way for one program to talk to another over the internet, and an API key is the long password a service gives your program. Anyone who holds the key can act as you and spend your money.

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

The code contains the name only, so it can be saved or shared without exposing the key. How a `.env` file gets loaded differs by language and tool, so ask your assistant to set it up. Once a project is online, you enter these values in the hosting service's settings; see Chapter 10, Putting it online.

### Where secrets must never go

- **Never in the code.** If you see a key written inside a code file, ask the assistant to move it to an environment variable.
- **Never in git.** Git is the tool that saves versions of your project. Add `.env` to `.gitignore`, the list of files git leaves out, before your first commit (saved snapshot), so it never enters the project's history. Chapter 6, Git: your undo button, explains what to do if it was committed first.
- **Never in the chat.** Do not paste a key or password into a conversation with an assistant. What you type is sent to the provider's servers and may be stored. Put the value in the `.env` file yourself, by hand.
- **Never in a screenshot, email or shared document.**

A coding agent, which works inside your project folder, can usually read any file in it, including `.env`. Assume that anything it can read may be sent to the provider. Some tools let you exclude files; ask yours how. In development, use test keys where the service offers them, and keep the keys for anything important out of folders an agent works in.

!!! tip "Give each key as little power as possible"
    Many services let you create a key limited to one job, such as sending email. Use a separate key for each project, so cancelling one does not break the others.

### If a secret leaks

If a key has been pasted into a chat, committed, or pushed (sent) to a repository hosting service, act at once, in this order.

1. Sign in to the service that issued the key and cancel it. This may be called revoking or deleting.
2. Create a new key and put it in your `.env` file.
3. Check the service's usage page and your bill for activity you do not recognise.
4. Only then tidy up the place where it leaked.

Deleting the key from a file does not make it safe again, because copies remain in git's history and in the chat log. Only cancelling it does.

## Permissions for coding agents

A coding agent acts on your computer with your permissions: it can change and delete files, install software and run commands. Start with the strictest setting, where it asks before every command and every file change. Read each request, and question any you do not understand.

Prompt 26 in Chapter 12, Prompts you can copy, asks what a command changes, whether it can be undone, and the worst that could happen.

Be wary of any mode that approves everything automatically, because it removes the moment where you can catch a mistake. If you want to use one, first ask your assistant about running the agent in an isolated environment, often called a sandbox or container: a walled-off space that cannot reach the rest of your computer.

### Commands to be careful with

Pause on anything in this table and ask for the reason. The git commands that can destroy work have their own table in Chapter 6, Git: your undo button.

| What you see | What it does | Why to pause |
|---|---|---|
| `rm -rf`, `del`, `rmdir`, `Remove-Item -Recurse` | Deletes files and folders | No recycle bin. One wrong path can remove far more than intended |
| `sudo`, or "run as administrator" | Runs with full control of the computer | Removes the usual protections |
| A download piped straight into `sh` or `bash` | Fetches a script from the internet and runs it at once | You are running code nobody has looked at |
| Install commands such as `pip install` or `npm install` | Downloads a package, which is other people's code | A misspelt or invented package name can fetch something malicious |
| `DROP`, `DELETE`, `TRUNCATE`, or "reset the database" | Removes stored records | Fine on test data, serious on real data |
| Commands that deploy, publish or send | Puts something in front of other people | Hard to take back |

These habits limit the damage of any mistake.

- **Work on copies.** Never point a new tool at the only copy of anything.
- **Commit before risky steps.** A saved state makes a bad change easy to undo.
- **Keep the agent in the project folder.** Do not open it in your home folder or a shared drive, and question any command that names a path outside the project.

!!! warn "Instructions hidden in content"
    An agent that reads web pages, emails or documents can be misled by text inside them that is written to look like instructions. Be careful about letting an agent read material you do not trust while it can also run commands or reach your accounts.

## Personal data and privacy

Personal data is information about an identifiable person: names, email addresses, phone numbers, staff records, anything a customer typed into a form. The website's contact form collects it, and the equipment loan tracker stores who borrowed what.

Many countries have privacy laws that set out what you may collect, how you must protect it and what you must tell people. The rules differ by country and by type of organisation. If your tool will hold other people's personal data, find out which rules apply, starting with whoever handles privacy where you work.

Some cautious defaults hold nearly everywhere.

- **Build and test with made-up data.** Ask the assistant to generate realistic fake records. Keep real customer data out of chats and out of folders an agent can read.
- **Know where your words go.** What you send to an AI tool is processed on the provider's servers. Read the provider's settings and terms for how long it is kept and whether it is used to improve their systems. Business plans and personal plans often differ.
- **Say what you do with it.** A line beside a form that says what the details are used for and who receives them is a sensible minimum, and some laws require more.
- **Collect the minimum.** If the contact form needs a name, an email and a message, do not ask for a phone number or date of birth.
- **Limit who can see it, and delete what you no longer need.** Put real data behind a login and keep the files out of git.

Health, financial, identity and children's data carry stricter duties. Chapter 13, Knowing the limits, explains why these are cases for a professional.

## Money

Some services charge by use: each email sent, each request made, each hour a server (a computer that runs your project online) is switched on. A bug that repeats a request in a loop, a leaked key, or a server left running can produce a bill out of proportion to the size of your project.

- [ ] Before signing up to any service, ask the assistant whether it has a cost, and confirm on the service's own pricing page.
- [ ] Set a spending limit or budget alert wherever one is offered, and find out whether it is a hard stop or only a warning email. Many are warnings only.
- [ ] Prefer prepaid credit where it is available, so the most you can lose is what you loaded.
- [ ] Look at the usage page in the first days, and check what happens when a free allowance runs out.
- [ ] When a project ends, delete its keys, stop its servers and cancel its subscriptions.

If your AI tool charges by use, a coding agent left to run can consume a lot quickly. Set a limit on that account too.

!!! warn "Ask before anything is created in your name"
    An agent signed in to a service may be able to create paid resources. Add a standing rule to your project instructions file: ask before creating, upgrading or enabling anything that costs money.

## Licences

Almost every project built with an assistant uses libraries, which are reusable code written by others. Each comes with a licence, the terms under which you may use it. A few carry conditions that matter if you share or sell what you build.

| Kind of licence | Well-known examples | In broad terms |
|---|---|---|
| Permissive | MIT, BSD, Apache 2.0 | Use is allowed, including commercially, provided you keep the copyright and licence notices |
| Copyleft | GPL, AGPL | Use is allowed, with a duty to share your own source code under the same terms in some circumstances, mainly when you distribute the software, and under the AGPL when people use it over a network |
| No licence stated | Code posted with no licence file | No permission has been given. Treat it as not usable until you find out |

This table is a simplification, and the licence text itself is what counts. For a script that runs only on your own computer, licences rarely cause trouble. Before you hand software to customers, publish it or sell it:

- ask the assistant to list every library the project uses and the licence of each
- confirm the answers against each library's own licence file, because assistants sometimes get this wrong
- check the licences of fonts, icons, images and templates as well
- get proper advice if anything is copyleft, unlicensed or unclear and you plan to distribute or sell.

Code written by an assistant raises two further questions. It can occasionally reproduce existing code closely, and the law on who owns AI-generated material is unsettled and differs between countries. Read your tool's terms on ownership of output, and take advice before selling a product built this way.

## Your employer's rules

If you are building something for work, on work time or with work data, your employer's rules apply before any advice in this guide. Breaking them can be a disciplinary matter even when nothing leaks. Find out, preferably in writing:

- [ ] Is there a policy on AI tools? Which tools are approved, and on which kind of account?
- [ ] What may be put into them? Many organisations forbid customer data, source code (the code itself), financial figures or confidential documents.
- [ ] Am I allowed to install software or run my own scripts on a work computer?
- [ ] May I connect a tool to company systems, such as a shared drive, a database or the email system?
- [ ] Who owns what I build?
- [ ] Who in IT or security should know about a tool that colleagues will rely on?

Until you have a clear yes, do not paste company code, customer records, credentials (passwords and keys) or internal documents into any AI tool, and do not use a personal account for company material. If a tool is not on the approved list, assume the answer is no.

Employment contracts commonly give the employer rights over work made in the course of your job, and sometimes over work made with their equipment or information. If you hope to keep or sell what you build, read your contract and take advice before you start.
