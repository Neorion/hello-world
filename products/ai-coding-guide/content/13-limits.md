# Knowing the limits

The method in this guide is enough for small tools where a mistake costs you an afternoon. Some software can cost other people their money, their privacy or their safety when it goes wrong. This chapter says where that line is, how to hand a project to a developer, and what upkeep a finished tool needs.
{: .lede }

## Why the checks are not enough here

The five checks tell you whether a tool does what you asked in the cases you thought to try. They cannot tell you what you did not think to ask. A professional brings knowledge of how systems of a particular kind fail and are attacked, the legal duties that come with them, and the habit of being responsible when something breaks at night. An assistant can describe all of that well. It cannot carry the responsibility, and you cannot verify its work in an area where you do not know what right looks like.

Ask one question about any project: if this is wrong, or broken into, who is hurt and how badly? If the answer is "me, mildly", carry on. If it is somebody else, or badly, read the rest of this section first.

## What to get a professional for

| Kind of project | Why it is different | What you can still do |
|---|---|---|
| Taking payments yourself | Card details are a target for theft, and handling them brings security rules set by the card industry, and often legal duties too. | Use an established payment provider's hosted payment page or payment link, so card details never touch your code. |
| Sensitive personal or health data | Many countries have laws on how it is collected, stored and shared, with penalties, and a leak cannot be undone for the people in it. | Keep such data in a product built and certified for it. Build tools that work without it. |
| Anything safety-related | A wrong answer can injure someone: doses, structural or electrical calculations, machinery, alarms. | Build aids for your own convenience that a qualified person still checks. |
| Systems many people depend on | When payroll, bookings or stock for a whole organisation stops, the cost grows every hour, and you are the only one who can fix it. | Build a prototype that shows what is wanted, and hand it over. |

A few notes on each.

**Payments.** Even with a hosted payment page, the part of your code that hears "this order has been paid" needs care, because a mistake there gives goods away or charges people twice. If money moves because of your code, have a developer review that part before launch.

**Personal data.** Names and email addresses in a contact form are personal data too, and Chapter 9, Secrets, safety and money, covers the everyday care they need. The line for professional help is data that could seriously harm someone if it leaked: health records, financial details, identity documents, information about children, or anything about a person's legal or immigration status. This guide cannot tell you which laws apply to you. They vary by country and by industry, and that question is for a lawyer or a privacy adviser.

**Safety.** Software in regulated fields such as medicine, aviation and building is usually subject to its own rules about how it is developed and tested. A tool that appears to work is not evidence that it is safe.

**Dependence.** The loan tracker in Chapter 11, Three worked projects, sits near this line. If it stops for a day, the office goes back to a paper sheet. Before others rely on any tool you build, decide what they will do when it is down and who can fix it when you are on holiday. If there is no good answer to either, it needs a proper owner.

!!! warn "At work, the decision may not be yours"
    Your employer may already have rules on who can build tools that hold company or customer data, and where those tools may run. Ask before you build, and again before you put anything into use.

## Handing a project to a developer

A prototype built with the loop is a good thing to hand over. A working example and a clear brief tell a developer more than a long meeting. Expect them to rebuild parts of it, sometimes most of it. That is a normal outcome and does not mean the first version was wasted: the brief and the test cases carry over even when the code does not.

Put these together before the first conversation.

- [ ] The brief, all seven parts, brought up to date with what the tool actually does now.
- [ ] Access to the repository (the project folder with its git history), including the commit messages.
- [ ] The project instructions file, if you kept one.
- [ ] A README that explains how to run the tool, tested by following it yourself.
- [ ] Your known-answer cases and any automated tests, with a note of which pass.
- [ ] A list of every account and service the project uses: hosting, domain, database, form or email services, and who pays for each.
- [ ] A list of what you know is wrong, unfinished or untested. Be blunt. It saves their time and your money.
- [ ] A note of what data the tool holds, where, and how it is backed up.

!!! warn "Do not email the secrets"
    List the secrets the project needs by name, and leave the values out of every document and message. Pass the values over through a password manager's sharing feature or another channel the developer suggests, and replace them with new ones once the handover is complete.

Tell the developer plainly that the code was written with an AI assistant and that you cannot read it. A good one will want to know that, and it tells them where to look hardest. Then say what you want from them: a review before launch, taking over one risky part, or owning the whole thing.

!!! say "Preparing the handover"
    "I am handing this project to a professional developer. Write a handover note for them: what the project does, how it is structured, how to run it and its tests, every outside service and secret it needs by name only, and every shortcut, known problem or untested area you are aware of. Be frank about weaknesses."

Check that note with a second review in a fresh session before you send it. A handover note can be confidently wrong in the same way code can.

## Maintenance

Software that nobody changes still stops working, because the things around it change. The till system adds a column to its export, a dependency (other people's code that yours relies on) gets a security fix, a service your tool calls alters its rules, or the language runtime on your computer is updated. Plan for a small amount of upkeep for as long as the tool is in use.

| Job | When |
|---|---|
| Run the tool and compare one result with a known answer | Every use for a script. Monthly for anything online. |
| Apply security updates to dependencies, one small step at a time | When your tools or host warn you, and at least every few months for anything online |
| Check backups exist, and restore one | Monthly check. Restore once or twice a year. |
| Renew the domain and paid plans. Check bills against your limits. | As they fall due |
| Bring the brief and the README up to date | Whenever the tool changes |

When something does need changing, use the loop exactly as you did to build it: update the brief, ask for a plan, take one small step, check, save. Start the session with the brief and the project instructions file, because the assistant remembers nothing of the original build. This is where your commit messages and your README pay for themselves.

Decide, too, when a tool should be retired. If nobody uses it, switch it off, cancel the services it runs on so they stop costing money, and delete any personal data it held once you are sure it is no longer needed and no rule requires you to keep it. An online tool that nobody is watching is still open to strangers, as Chapter 10, Putting it online, explains.

## The short version

- Build freely where a mistake costs only you, and not much.
- Use an established product for payments and for sensitive data, and keep both out of your own code.
- Do not build anything where a wrong answer could injure someone.
- Before other people depend on a tool, decide who owns it and what happens when it is down.
- Keep the brief, the README, the tests and the list of accounts current, so that you or a developer can pick the project up at any time.
