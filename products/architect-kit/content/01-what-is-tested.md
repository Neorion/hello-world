# What the interview is really testing

Many candidates who fail architect interviews do not fail on knowledge. They fail because they answered a different question from the one being asked: they showed how much they know when the interviewer wanted to see how they decide.
{: .lede }

## The job behind the interview

A solution architect is the person accountable for the shape of a solution: which components exist, how they talk to each other, what is bought and what is built, and which risks are accepted. The work is mostly decisions made with incomplete information, on behalf of people who will have to live with them. Delivery teams build what you design. Operations teams run it at three in the morning. Finance pays for it. Security signs off on it. Each of them needs something different from you.

That is why the interview looks the way it does. An employer cannot watch you work for six months, so they compress the job into a few hours and look for five signals.

## The five signals

### 1. You bring structure to ambiguity

You will be given a problem with half the information missing, on purpose. The interviewer wants to see whether you notice what is missing and ask for it in a sensible order, or whether you start drawing boxes straight away. Starting to draw in the first two minutes is one of the surest ways to do badly in a design round.

### 2. You reason in trade-offs

There is no correct architecture, only one that fits a set of constraints better than the alternatives. A strong candidate says "I would choose A here because of X, and the price is Y. If Z were true I would choose B." A weak candidate says "the best practice is A."

### 3. You have breadth, and you are honest about depth

Nobody is deep in everything. Interviewers probe until they find the edge of your knowledge, then watch what you do. The right move is to say where your direct experience ends and reason from principles past that point. Bluffing is usually detected, because the next question goes one level deeper, and it costs more than the gap would have.

!!! say "Useful words at the edge of your knowledge"
    "I have not run that in production myself. From what I understand of how it works, I would expect the main concern to be X, and I would want to validate that with someone who has operated it before committing."

### 4. You can explain it to anyone

The same design has to be explained to an engineer, a project manager and a finance director. Expect to be asked to do exactly that. Watch for the instruction hidden in a question such as "how would you explain this to the business sponsor?" It means: drop the jargon, lead with the outcome and the cost, and stop talking sooner.

### 5. You have delivery and commercial judgement

Architecture that cannot be built by the team you have, in the time you have, for the money you have, is a drawing. Interviewers listen for whether you mention migration paths, team skills, licence and running costs, operational burden and what you would deliberately leave until later.

## Four kinds of solution architect role

The title covers different jobs. Find out which one you are interviewing for, because the weighting of the five signals changes.

| Role type | What you mainly do | What the interview leans on |
|---|---|---|
| In-house (enterprise) | Design solutions inside one organisation's existing estate, standards and politics | Integration with legacy systems, governance, stakeholder handling, pragmatism |
| Consultancy or systems integrator | Design for clients, often across industries, usually with delivery pressure | Structured thinking, client communication, estimating, breadth |
| Vendor or pre-sales | Show how the vendor's product solves the customer's problem | Discovery questions, presenting, handling objections, product depth |
| Cloud provider or partner | Design on one platform to its reference patterns | Platform depth, well-architected trade-offs, customer scenarios |

!!! tip "Ask the recruiter this before the first interview"
    "Could you tell me what the stages are, who I will meet at each one, and whether there is a design exercise or a presentation?" Recruiters almost always answer, and the answer tells you which chapters of this guide to spend your time on.

## What interviewers write down

After you leave, the panel has to justify a decision to each other. They are not writing "knew what a message queue was." They are writing sentences like these:

- "Asked good clarifying questions before designing. Found the availability requirement without being prompted."
- "Jumped to a microservices design, could not explain why when challenged."
- "Explained the trade-off between the two options clearly and picked one. Changed their mind sensibly when I added a constraint."
- "Could not describe their own contribution on the project they presented."

Every one of those notes describes behaviour. None describes a fact the candidate knew or did not know. The rest of this guide is organised to produce the first and third kind of note.

## Coming from another role

If you have not held the architect title, your interviewers know that. They are judging whether you already think like one. Three points help.

- **You have made architecture decisions without the title.** Choosing a library, deciding how two services communicate, pushing back on a requirement, planning a migration: these are architecture decisions at a smaller scale. Chapter 7 shows how to present them.
- **Talk about the decision, not the build.** Engineers tend to describe what they implemented. Architects describe why that option was chosen over the others, and what it cost.
- **Widen your view one layer.** If you are a developer, learn enough about networking, identity and operations to ask sensible questions. If you come from infrastructure, do the same for application and data design. You do not need depth in the adjacent layer. You need to know what can go wrong there.
