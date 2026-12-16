# Choosing a tool and setting up

AI coding tools come in four kinds, and the kind matters more than the brand. This chapter helps you choose one for your project, lists what to install, and explains how the charges generally work.
{: .lede }

## The four kinds of tool

Many products offer more than one of these modes. Learn to recognise the kind and you can make sense of any product page.

| Kind | Where it runs | Who does the legwork |
|---|---|---|
| Chat assistant | A chat window in your browser or an app | You copy code out and paste results back |
| Editor assistant | Inside a code editor on your computer | It edits the files you have open; you accept or reject |
| Coding agent | In your project folder on your computer | It reads and edits files and runs commands itself |
| App builder | Entirely in your browser | It builds the app and hosts it for you |

### Chat assistant

You describe what you want, it replies with code, and you copy that code into a file yourself. When something fails, you paste the error message back.

It fits questions, explanations, drafting a brief, and small single-file scripts. Nothing needs installing to start.

The weakness is the copying. The assistant sees only what you paste or upload, so it works from a partial and sometimes out-of-date picture of your project. Beyond a few files this becomes slow and error-prone.

### Editor assistant

A code editor is a program for viewing and changing the plain text files that make up a project. An editor assistant lives inside one. It can see the files you have open, answer questions about them, and propose changes that you approve one at a time.

It fits people who are willing to look at the code as it changes, even without fully understanding it.

### Coding agent

A coding agent works in your project folder and runs commands itself. A command is a typed instruction to the computer, such as one that starts your program. You give the agent a task. It reads the relevant files, edits several of them, runs the program, reads any error, and tries again, reporting back when it is done or stuck. Some run in a terminal, which is a window where commands are typed. Others run inside a code editor or a desktop app.

It fits most of the projects in this guide, because it can see the whole project and run things. It also carries the most risk. A tool that can run commands on your computer can delete or overwrite files. Agents normally ask permission before acting, and you choose how much freedom to give. Read Chapter 9, Secrets, safety and money, before you loosen those settings.

### App builder

An app builder runs entirely in your browser. You describe an app, it builds one, shows it to you working, and puts it online at a web address. Hosting, meaning the computer that keeps your app available on the internet, is part of the service.

It fits web pages and simple web apps when you want something visible quickly with nothing installed.

Check three things before you commit to one:

- **Can you take the code with you?** If the builder lets you export the code, you can move elsewhere later. If it does not, your project lives and dies with that service.
- **What do you pay while it is running?** Hosting charges usually continue for as long as the app is online.
- **Where is the data kept?** If the app stores information about people, you need to know where it is held and who can see it.

## Which kind for which project

| Project | A good fit | Why |
|---|---|---|
| Monthly report script | Coding agent, or a chat assistant | It runs on your own computer against your own files |
| One-page website | App builder, or a coding agent | A builder gets it online fastest; an agent gives you more control |
| Equipment loan tracker | Coding agent | Several files, a database and a login need a tool that sees the whole project |

If you cannot decide, start with a chat assistant for planning and questions, and add a coding agent when you begin building. The method in the rest of the guide applies to all four kinds. With a chat assistant you carry out by hand some steps that a coding agent does itself, such as saving files and running commands.

## What to install

An app builder needs only a browser. For the other three kinds, set up the following. The exact steps differ between Windows, macOS and Linux, so ask your assistant for the steps for your system and follow them one at a time.

### A code editor

Install one even if you never intend to write code. It shows your project's files in a list down the side, opens any of them as text, and usually has a terminal built in. Several good editors are free. Do not use a word processor for code files, because it adds hidden formatting that breaks them.

### Git

Git is a program that records save points for a project so that you can go back to an earlier one. It is free. Some systems come with it already installed. To find out, open a terminal and type:

```bash
git --version
```

If a version number appears, you have it. If you see an error, or an offer to install it, ask your assistant how to install git on your system.

Git labels each save point with a name and an email address, so tell it yours once:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Chapter 6, Git: your undo button, explains how to use it.

### The language runtime your tool asks for

A programming language is the notation code is written in. A runtime is the program that carries out code written in a particular language. Without the right runtime installed, a script is only a text file.

Two languages cover most small projects: Python, common for scripts that process data, and JavaScript, common for websites and web apps. Outside a browser, JavaScript is usually run by a runtime called Node.js.

Do not install runtimes in advance. Wait until your tool or your project calls for one, then install that one. Some coding agents need a runtime themselves, and their setup instructions will say so. To check what you already have:

```bash
python --version
node --version
```

On some systems the first command is `python3` in place of `python`. A "command not found" message means that runtime is not installed, or that the terminal cannot find it yet. Closing and reopening the terminal after an install often cures the second case.

### A place for your projects

Make one folder to hold all your projects, with a short name and no spaces, such as `projects` inside your home folder. Give each project its own folder inside it. If you can, keep this folder out of any location that syncs automatically to a cloud drive, because sync tools and git can interfere with each other.

## Accounts

You need one account to start and may add two later.

- **The AI tool.** Use an email address you control and turn on two-step sign-in if it is offered. Look at the privacy settings before you paste anything in. Providers differ on whether your conversations may be used to improve their systems, and it can depend on the plan you are on.
- **A repository hosting service, later.** A repository is a project folder with its git history. Services such as GitHub keep a copy online as a backup. Chapter 6, Git: your undo button, covers this.
- **A hosting service, later, and only if the project goes online.** See Chapter 10, Putting it online.

!!! warn "Check your employer's rules first"
    If the project involves your job, find out whether you are allowed to use AI tools for work and which ones, before you sign up and before you paste in anything belonging to your employer. Chapter 9, Secrets, safety and money, covers this.

## How pricing generally works

Prices and plan names change too often to print. The two models underneath them are stable.

**Subscription.** You pay a fixed amount each month for use up to a limit. When you reach the limit you wait for it to reset or move to a larger plan. The bill is predictable, which makes this the safer choice while you are learning.

**Pay per use.** You are charged for the amount of text the assistant reads and writes. The unit is the token, a piece of text about the size of a short word. Costs follow usage, so a heavy month costs more.

Four things are worth knowing whichever you choose:

- **Agents use more than chat.** A coding agent reads many files and takes many steps for one request, and all of it counts. Long sessions cost more than short ones.
- **Free tiers exist.** They usually have tighter limits and may give you a less capable assistant. They are enough to try the idea.
- **App builders often charge in credits.** A credit buys a message or a unit of building work, and hosting may be charged on top.
- **Set a spending limit if one is offered.** With pay per use, a cap or a low prepaid balance protects you from a surprise. Chapter 9, Secrets, safety and money, goes further.

## Setup checklist

- [ ] I have chosen one kind of tool for my first project.
- [ ] I have checked my employer's rules if the project touches my work.
- [ ] I have an account with two-step sign-in turned on.
- [ ] I have read the tool's privacy settings.
- [ ] A code editor is installed and I can open a folder in it.
- [ ] `git --version` shows a version number.
- [ ] Git knows my name and email address.
- [ ] I have a `projects` folder outside any cloud-synced location.
- [ ] I have set a spending limit, or confirmed that none is available.

The next chapter, Chapter 3, The words you need, explains the terms your assistant will start using as soon as you begin.
