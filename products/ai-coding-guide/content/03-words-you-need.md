# The words you need

Your assistant will use technical words from its first reply. This chapter explains the ones that matter, in the order you are likely to meet them, so that you can follow what it says and ask for what you want.
{: .lede }

## How to use this chapter

Read it through once without trying to memorise anything. Come back when a word stops you. The Glossary at the end of the guide lists these terms and more in alphabetical order.

!!! say "When the assistant uses a word you do not know"
    "You used the word 'endpoint'. Explain it in one or two plain sentences, with an example from this project, and then carry on."

## Files and folders

- **File.** A named piece of stored information: a document, a picture, a piece of code. Everything in a software project is a file.
- **Folder (directory).** A container for files and other folders. "Directory" is the older word for the same thing, and assistants use both.
- **Path.** The address of a file or folder, written as the chain of folders that leads to it, for example `projects/report/sales.csv`. Windows writes paths with backslashes and other systems use forward slashes.
- **File extension.** The letters after the last dot in a file name, such as `.csv` or `.py`. They tell you and the computer what kind of file it is. Your system may hide extensions until you change a setting.
- **Plain text file.** A file containing only characters, with no fonts or layout. Code is plain text, and so is CSV, a common format for table data in which each line is a row and commas separate the columns.
- **Project folder.** The one folder that holds everything belonging to a project. You point your assistant at this folder, and it should not need to change anything outside it.

## The terminal

- **Terminal (command line).** A window where you control the computer by typing instructions. Most development tools are driven this way. A coding agent types into one for you.
- **Command.** One typed instruction, run when you press Enter. For example, `git status` asks git to report what has changed.
- **Option (flag).** An extra word added to a command to adjust what it does, usually starting with one or two hyphens, as in `git --version`.
- **Working directory.** The folder the terminal is currently "in". Commands act on this folder unless told otherwise, so many puzzling errors come from being in the wrong one.

!!! tip "Two commands worth knowing"
    `cd` followed by a folder name moves the terminal into that folder. `pwd` prints the folder you are in on macOS and Linux; on Windows, ask your assistant for the equivalent in your terminal.

## Code and languages

- **Code (source code).** Instructions for a computer, written as text in a programming language.
- **Programming language.** A notation for writing code. This guide's examples mostly involve Python, which is common for scripts that handle data, and JavaScript, which runs in every web browser. Web pages also use HTML for content and CSS for appearance.
- **Script.** A small program, often a single file, that does one job when you run it and then stops.
- **App (application).** A program that people use through screens and buttons. A web app is one you use in a browser.
- **Runtime.** The program that carries out code written in a particular language. You install it once, and your scripts will not run without it.
- **Bug.** A mistake in a program that makes it behave wrongly. Finding and fixing bugs is called debugging.
- **Error message.** The text a program prints when it cannot continue. It usually names the file and line where it stopped. Chapter 8, When it goes wrong, shows how to read one.

## Dependencies

- **Library (package).** Ready-made code written by someone else that your program uses, so that common jobs such as reading a spreadsheet file do not have to be written from scratch.
- **Dependency.** Any library your project needs in order to run. Projects keep a list of them in a file, for example `requirements.txt` in many Python projects and `package.json` in JavaScript ones.
- **Package manager.** The tool that downloads and installs dependencies. Python's usual one is called pip and JavaScript's is called npm.
- **Version.** A numbered release of a library, runtime or tool. Code written for one version can fail on another, so the dependency list normally records which versions the project uses.

!!! warn "Every dependency is someone else's code"
    Installing a library runs code from the internet on your computer. Ask your assistant what each new dependency is for and whether the project can do without it. Chapter 9, Secrets, safety and money, covers the risks and the licences that come with libraries.

## Git

- **Git.** A program that records the history of a project as a series of save points, so that you can see what changed and go back.
- **Repository (repo).** A project folder whose history git is tracking.
- **Commit.** One save point: a snapshot of the project's tracked files with a short message saying what changed. In this guide, "Save" in the loop means making a commit.
- **Branch.** A separate line of work inside a repository. You can try a change on a branch without disturbing the version that works.
- **Remote.** A copy of the repository kept on another computer, usually a hosting service such as GitHub. Sending your commits to it is called pushing, and it serves as a backup.

Chapter 6, Git: your undo button, teaches the handful of commands you need.

## The web

- **Browser and server.** The browser is the program on your device that displays web pages. A server is a computer, or a program on one, that waits for requests and sends back pages or data.
- **Front end.** The part of a website or app that runs in the browser: what people see and click.
- **Back end.** The part that runs on a server, out of sight. It applies the rules, checks who is logged in, and reads and writes stored data.
- **Database.** An organised store of records that a program can search and update. SQLite is a simple one that keeps the whole database in a single file, which suits small projects.
- **API.** A defined way for one program to ask another for information or action. When your app looks up a postcode or sends an email through an outside service, it is calling that service's API.

A one-page website with no form can be front end only. The equipment loan tracker needs all of these: a front end for the screens, a back end for the rules and the login, and a database for the loans.

## Running and deploying

- **Run.** To start a program so that it does its work.
- **Local (localhost).** "Running locally" means running on your own computer, where only you can reach it. A web app running locally appears in your browser at an address beginning with `localhost`, often followed by a colon and a number.
- **Build.** A step some projects need, which turns the code you edit into the files that actually get served or run. Your assistant will tell you if yours has one.
- **Deploy.** To put a program on a server so that other people can use it.
- **Hosting.** The service that provides that server and keeps it running.
- **Domain.** The name people type to reach a site, such as `example.com`. You rent it by the year from a company called a registrar.

Chapter 10, Putting it online, covers deploying, hosting and domains.

## Secrets

- **Secret.** Any value that would let someone act as you if they saw it: a password, a key, a database login.
- **API key.** A long string of characters that identifies you to a service. Anyone who has your key can use the service as you, and if the service charges, you get the bill.
- **Environment variable.** A named setting kept outside the code and handed to the program when it runs. It is the standard place for secrets, because the code can then be shared without them.
- **.env file.** A plain text file in the project folder that holds environment variables for that project. It must never be committed to git or pasted into a chat.

Chapter 9, Secrets, safety and money, explains how to handle all four safely.

## Putting the words together

Here is how an assistant might describe the first step of the equipment loan tracker. Every technical word in it is defined above.

```text
I'll create a new repository in your project folder and add
a back end in Python with a SQLite database. That needs one
dependency, which I'll install with the package manager and
record in requirements.txt. The app's secret key will go in a
.env file as an environment variable, and I'll make sure git
ignores that file. Then I'll run the app locally so you can
open it in your browser, and commit once you've checked it.
```

In plain English: it will set up save points, write the behind-the-scenes part of the app in Python, store the data in a single file, install one piece of borrowed code and note it down, keep a private value out of the code, start the app on your computer for you to look at, and make a save point when you are satisfied.

If you can follow that paragraph, you have the vocabulary for the rest of the guide.
