# Putting it online

Many useful tools never need to go online at all. This chapter helps you decide whether yours does, pick the kind of hosting that fits, and understand what changes once people you have never met can reach what you built.
{: .lede }

## Do you need hosting at all?

Hosting means renting space on a computer that is always switched on and connected to the internet, so that other people can reach your work when your own computer is off. It adds cost, upkeep and risk, so first ask whether you can do without it.

- **A script you run yourself,** such as the monthly report script, needs no hosting. It runs on your computer and produces a file you can share.
- **A tool for a few colleagues in one office** may not need it either. Ask your IT team whether a computer on the office network would do.
- **A public website, or a web app people use from different places,** does need hosting.

If the answer is no, stop here. A script that lives in a folder, is saved with git and has a remote copy as a backup (see Chapter 6, Git: your undo button) is a finished project.

!!! warn "At work, ask before you publish"
    Putting a company tool or company data on a hosting account you opened yourself can break your employer's rules, even with good intentions. Chapter 9, Secrets, safety and money, covers this.

## Three kinds of hosting

Hosting companies and their plans change often, so this guide describes the three kinds and leaves the names out. Your assistant can list current options for each. Read the provider's own pages for what a plan includes before you sign up.

| Kind | What it is | Fits |
|---|---|---|
| Static site hosting | Stores your files and sends them to visitors unchanged. No program of yours runs on the host. | The one-page website. Any site made of pages, styles and images. |
| App platform | Runs your program for you. You hand over the code, and the platform installs what it needs and keeps it running. | The equipment loan tracker. Anything with a login or a database. |
| Your own server | A rented computer you control completely, and must look after completely. | Rarely a first project. |

### Static site hosting

A static site is a set of files that is the same for every visitor: pages written in HTML, styles and images. This is the simplest and safest kind of hosting, because no program of yours is running that could crash or be broken into. Many static hosts publish a new version each time you send a commit to your remote repository (the online copy of your project), which makes publishing part of the loop.

A static site cannot receive a contact form by itself, because nothing on the host is running to catch the message. The usual answers are a form service, a third party that receives each message and emails it to you, or a form feature that some static hosts include. Chapter 11, Three worked projects, shows this choice being made.

### App platform

An app platform runs your back end, the part of an app that runs on a server and talks to the database. You connect the platform to your repository, tell it the command that starts your app, and enter your secrets on its settings page as environment variables (named settings kept outside your code). The platform looks after the server, its security updates and usually HTTPS.

One detail catches many first projects. On some app platforms, files your app writes while it runs are wiped each time a new version is published or the app restarts. If your database is a single file in the project folder, as it is with SQLite, your data can vanish at the next update. The platform may offer permanent storage you can attach, or a separate database service.

!!! say "Before choosing a platform"
    "This app keeps its data in a SQLite file. If I publish it on an app platform, where will that file live, and will it survive a restart or a new version? Tell me what to look for in the platform's documentation."

### Your own server

Renting your own server gives the most control. In exchange you take on the jobs the other two kinds do for you: security updates, the firewall (the filter that decides which connections are let in), HTTPS, backups, and restarting the app after a crash. An assistant can walk you through each one, but nobody will remind you to do them next month. For a first project, choose one of the other two kinds unless you have a specific reason and someone experienced to call.

An app builder, one of the four kinds of tool in Chapter 2, Choosing a tool and setting up, hosts what it builds for you. Find out early whether you can export your code and data, so that you can move if the service changes or closes.

## A domain name

A domain is the name people type to reach your site. You rent it by the year from a company called a registrar, and you point it at your host by editing DNS records, the public entries that say which computer answers for which name. Your host will tell you which records to add.

- Register the domain in your own name or your business's name, with an email address you will still have in five years. Whoever holds the registrar account controls the name.
- Turn on automatic renewal. A lapsed domain takes down your site and any email on that domain, and someone else may then be able to register it.
- DNS changes can take from minutes to a day or so to reach everyone, so a site that does not appear at once is not necessarily broken.

Most hosts also give you an address under their own name, which is fine for testing and for internal tools.

## HTTPS

HTTPS is the encrypted form of the connection between a visitor's browser and your site, shown by the padlock in the address bar. Without it, anything a visitor types, including passwords and contact form messages, can be read along the way, and browsers warn people that the site is not secure.

Static hosts and app platforms usually set up HTTPS for you, on your own domain as well, and renew the certificate (the file that proves the site is yours) automatically. Your part is to check: open the site with `https://` at the front, then confirm that the plain `http://` address sends you on to the secure one. On your own server, HTTPS is a job you do yourself.

## Backups

A backup is a copy kept somewhere else that you can restore from. Git and your remote repository already back up your code. They do not back up your data. The records in the database and any files people upload live on the host, outside the repository, and should stay out of it.

- Find out whether your host backs up the database, how often, and how long it keeps the copies. If it does not, ask your assistant to help you schedule a copy to a different place.
- Keep at least one copy away from the host, so that losing the account does not lose both the app and its backups.
- Practise a restore once. Until you have restored from a backup, you do not know that it works.
- A backup holds everything the database does, including personal details. Protect it as carefully as the live data.

## Keeping it running

Something online needs a little regular attention. Put a monthly reminder in your calendar.

- [ ] Open the site and use its main feature once, as a visitor would.
- [ ] Look at the host's logs (its running record of what happened) for repeated errors.
- [ ] Compare the bill and usage figures with the spending limit you set.
- [ ] Confirm that the latest backup exists and is recent.
- [ ] Check renewal dates for the domain and any paid plans.
- [ ] Ask your assistant whether any dependencies (other people's code that yours relies on) have security updates, and apply them one small step at a time using the loop.

Free plans often put an app to sleep when nobody is using it, so the first visit after a quiet spell is slow. Whether that matters depends on who uses the app.

## When strangers can reach it

On your own computer, the only person who can try things is you. Online, anyone can, and so can automated programs that work through addresses across the internet looking for weak spots. They are not interested in you in particular, and a small or new site is not overlooked.

Until now, the test was whether the tool did the right thing when used properly. A public tool also has to behave when it is used wrongly on purpose.

| Once it is public | What to do about it |
|---|---|
| Anyone can type any address, including pages meant for logged-in users | Test every private page while logged out. Chapter 11 shows this going wrong. |
| Anyone can send any input: empty, enormous or deliberately malformed | Check input on the server, since checks in the browser can be bypassed. |
| Forms attract automated spam | Add spam protection and keep email addresses out of the page's code. |
| Your code may be visible | Keep secrets in the host's settings and out of the code. See Chapter 9. |
| Usage can cost money | Set spending limits and alerts on every paid service. |
| You may hold other people's details | Collect as little as you can, and find out which privacy rules apply to you. |

!!! tip "Run the checks again before launch"
    The five checks in Chapter 7, Checking work you cannot read, apply to the published version as well as the one on your computer. Ask for a second review in a fresh session with one question: "This is about to be reachable by anyone on the internet. What could a stranger do with it that I would not want?" The templates that come with this guide include a pre-launch checklist.

Some projects should not be published by a non-developer without professional help, however well the checks go. Chapter 13, Knowing the limits, says which ones.
