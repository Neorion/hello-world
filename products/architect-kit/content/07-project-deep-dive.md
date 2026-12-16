# The project deep dive

At some point you will be asked to describe something you have worked on. It is the round candidates prepare least and the one where an interviewer learns most, because it is based on what you have actually done, in more depth than any other round.
{: .lede }

## What they are looking for

- **Is it real?** Detail is the test. People who did the work can go three questions deep on any part of it.
- **What was yours?** They are separating your decisions from the team's.
- **Did you see alternatives?** A decision with no rejected options looks like a default, not a decision.
- **Do you know what it cost?** Every design has a weakness. They want to hear that you know yours.
- **Have you learned from it?** Hindsight shows judgement.

## A structure for telling it

Use six parts. The whole first telling should take two to three minutes; they will ask for more where they want it.

| Part | What to say | Length |
|---|---|---|
| **Context** | The organisation, the problem, why it mattered, your role | 20&nbsp;sec |
| **Constraints** | The numbers and limits that shaped the design: scale, deadline, budget, existing systems, regulation | 20&nbsp;sec |
| **Options** | The two or three approaches that were seriously considered | 30&nbsp;sec |
| **Decision** | What was chosen, why, and what was given up | 40&nbsp;sec |
| **Outcome** | What happened, with a number if possible | 20&nbsp;sec |
| **Hindsight** | What you would do differently and why | 20&nbsp;sec |

!!! example "A story told in this shape"
    "I was the technical lead on replacing the booking system for a regional transport operator. The old one fell over every time timetables changed, because a few hundred thousand people checked their journeys in the same hour.

    The constraints were a fixed go-live before the summer timetable, a team of six, and a back-office scheduling system we could not change that could only handle a few requests a second.

    We looked at three approaches: scaling up the existing system, calling the scheduling system live behind a cache, or publishing timetable data into a separate read store that the public site would use.

    I recommended the separate read store. Public traffic would never touch the scheduling system, so peaks could not bring it down. The cost was that timetable changes took a few minutes to appear, and we had to build and monitor the publishing step.

    At the next timetable change the site handled about eight times its previous peak with no outage, and calls to the contact centre that day roughly halved.

    Looking back, I underestimated the publishing step. We treated it as plumbing and it caused our only serious incident, when a partial publish showed some routes as cancelled. I would now design that as a first-class component with validation and an all-or-nothing switch."

Notice what makes it work: a concrete problem, real constraints, more than one option, a clear personal recommendation, a measured result, and a hindsight that is a real mistake with a specific lesson.

## Prepare three stories

One story is not enough, because you will be asked for different kinds. Prepare three, using the worksheet in the kit.

1. **Your strongest design.** The one where you had the most influence on the architecture. This is your default answer.
2. **One that went wrong.** A design or project with a real problem: an outage, a missed date, a decision you would reverse. Interviewers trust candidates who can describe failure calmly.
3. **One where people were the hard part.** A disagreement, a difficult stakeholder, a team that did not want the design. This doubles as material for the behavioural round.

For each, write down the numbers before the interview: users, volumes, team size, duration, cost if you know it, and the result. Numbers you have to invent on the spot sound invented.

## "I" and "we"

Say "we" for what the team did and "I" for what you personally decided, proposed or did. Candidates who say only "we" leave the interviewer unable to tell what they contributed. Candidates who say only "I" on a project that obviously needed thirty people sound unreliable.

!!! say "Separating your part"
    "The team chose the platform before I joined. My part was the integration design: I proposed the event-based approach, wrote the decision record, and took it through the architecture review."

## Confidentiality

Do not disclose anything your employer or client would consider confidential: client names, security details, commercial terms, unreleased plans. Leave a client's name out unless the work is already public. Your employment contract or a non-disclosure agreement may set stricter limits, so check them. You can tell a good story without them. Say "a large retailer" or "a utility", round the numbers, and leave out anything that would identify a vulnerability. If asked for something you should not share, say so directly. Interviewers respect it, because they will want the same discretion from you.

## If you did not have the architect title

Choose the piece of work where you made or strongly influenced a structural decision, however small the scope, and tell it in the same six parts. A developer who chose how two services would communicate and can explain the alternatives is showing architectural thinking. Be straightforward about the scope.

!!! say "Framing a smaller scope honestly"
    "I was not the architect on the programme. Within my team's area I owned the design of the notification component, and that is the decision I would like to walk you through."

Then show that you understood the larger design around your part: why the overall architecture was the way it was, and one thing about it you would question. That is the bridge from your current role to the one you are applying for.

## The follow-up questions to rehearse

After your first telling, expect some of these. Prepare an answer to each for all three stories.

- Why that option and not the other one?
- What was the hardest technical problem, and how was it solved?
- Who disagreed with the design, and what happened?
- How did you know it was working after go-live?
- What happened when it failed?
- How much did it cost to run, and what drove that?
- What did security or compliance require, and how was that met?
- What would break first if usage grew tenfold?
- What technical debt did you knowingly take on?
- If you started again today, what would you change?
- What did you personally learn?
- Draw it for me.

The last one catches people out. Practise drawing each of your three stories in under three minutes, at the level of six to ten boxes.
