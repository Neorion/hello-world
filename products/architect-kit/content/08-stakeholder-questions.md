# Stakeholder and behavioural questions

An architect works by influence, not line authority. You rarely manage the people who build your designs, fund them or approve them. This round checks whether you can get good decisions made anyway.
{: .lede }

## The shape of a good answer

Most questions begin "tell me about a time when". Answer with a real, specific example in four parts, and keep it under two minutes.

1. **The situation**, in two sentences. Who wanted what, and why it was difficult.
2. **What you weighed.** The competing interests and what you considered doing. This is the part most candidates skip and the part that shows judgement.
3. **What you did.** Your actions, in order, including the conversation that mattered.
4. **What happened and what you took from it.** The result, and what you do differently now.

If the question is hypothetical ("what would you do if"), answer in the same order and, where you can, add "and that is close to something that happened to me", then give the example. Real examples are believed more than principles.

!!! warn "Three answers that damage you"
    **The hero story,** where everyone else was wrong and you were right. **The story with no conflict,** offered for a question about conflict. **The story that blames** a named group, such as "the business" or "security". Interviewers hear how you will talk about them.

## Twenty questions and what each is testing

### Disagreement and influence

| Question | What it tests | A strong answer includes |
|---|---|---|
| Tell me about a time you disagreed with a senior stakeholder about a technical direction. | Whether you can disagree and stay effective | Understanding their reason first, putting the trade-off in their terms (cost, risk, time), accepting the final decision and supporting it |
| A delivery team is not following your design. What do you do? | Whether you govern by conversation or by complaint | Finding out why first: the design may be wrong or impractical. Changing the design or the team's mind, and escalating only as a last step |
| How do you get agreement when two teams want different solutions? | Facilitation | Agreeing the criteria before debating the options, making the trade-off visible, getting a named person to decide, recording the decision |
| Describe a time you changed your mind about a design. | Ego | What new information arrived, how quickly you acted on it, how you told others |
| How do you handle a vendor pushing a product that an executive already likes? | Independence and tact | Evaluating against stated requirements, showing total cost and exit cost, giving the executive a clear recommendation and not a veto |

### Saying no and managing risk

| Question | What it tests | A strong answer includes |
|---|---|---|
| Tell me about a time you had to say no. | Whether your "no" is useful | Saying what would be needed for a yes, or offering a smaller or later alternative; explaining the risk in business terms |
| The project wants to skip a security or resilience requirement to hit a date. What do you do? | Risk ownership | Not deciding alone and not just refusing: stating the risk plainly, getting the accountable person to accept it in writing or fund the fix, agreeing a date to close the gap |
| How do you decide how much technical debt is acceptable? | Pragmatism | Debt taken knowingly with a reason, recorded, with a trigger for repaying it, versus debt nobody chose |
| Describe a design of yours that failed in production. | Honesty and learning | A real failure, your part in it, what you changed in how you work |
| How do you deal with a requirement you think is wrong? | Challenge | Asking what outcome is wanted, testing it with an example, proposing an alternative that meets the outcome |

### Communication

| Question | What it tests | A strong answer includes |
|---|---|---|
| Explain a complex technical decision you made to a non-technical person. Now explain it to me as that person. | Translation | Outcome first, an everyday comparison, cost and risk, no acronyms, short |
| How do you document architecture so that people actually read it? | Practicality | Short documents, diagrams at more than one level, decision records, kept next to the code or the work |
| How do you present options to a decision-maker? | Decision support | Two or three options, the same criteria applied to each, a clear recommendation, what happens if nothing is done |
| Tell me about a time you had to give bad news. | Courage | Early, direct, with options for what to do next |
| How do you work with people who know far more than you about a technology? | Humility and usefulness | Asking good questions, bringing the wider context they lack, not pretending |

### Ways of working

| Question | What it tests | A strong answer includes |
|---|---|---|
| How do you estimate something nobody has built before? | Handling uncertainty | Ranges not single figures, stated assumptions, comparison with similar past work, a small experiment to reduce the biggest unknown |
| How do you stay hands-on, and how hands-on should an architect be? | Self-awareness | Enough to keep judgement current and credibility with engineers; an honest account of what you still do yourself |
| How do you keep up with technology? | Curiosity with discipline | A specific habit, and an example of something you looked at and decided *not* to adopt |
| How do you balance architectural consistency with a team's autonomy? | Governance style | Few rules, well explained; a quick way to get an exception; involvement early instead of review late |
| What do you do in your first ninety days in a new architect role? | Maturity | Listening first, learning the existing estate and the people, finding one useful thing to deliver, no grand redesign |

## Three answers worked out

### "Tell me about a time you disagreed with a senior stakeholder."

!!! example "Outline answer"
    **Situation.** "A programme director wanted to go live in every region on the same day to meet a commitment made to the board. I thought the risk of a single launch was too high because the data migration had never been run at full volume."

    **What I weighed.** "Her concern was real: a phased launch looked like a slipped date. Mine was that a failed launch would cost more than a phased one. I could not just say it was risky. I needed to show the size of the risk and offer a way to keep her commitment."

    **What I did.** "I asked for half an hour, and brought one page: the three things most likely to go wrong, what each would cost, and a proposal to launch the smallest region two weeks early as a full-volume rehearsal while keeping the public date for the rest."

    **Result.** "She agreed to the early region. The rehearsal found a migration fault that would have affected every region. We fixed it and launched the others on the committed date. What I took from it is to bring a senior person a way to get what they need, not only a reason they cannot have it."

### "The team wants to skip the resilience work to hit the date."

!!! example "Outline answer"
    "First I would find out exactly what is being skipped and what happens if it fails: how likely, how bad, who is affected. Then it is not my decision to make alone, and it is not the project manager's either. It belongs to whoever is accountable for the service. I would put it to them in plain terms: 'If we go live without the standby, a database failure means roughly four hours of outage instead of a few minutes. We can accept that until the end of next quarter if you are comfortable, and I would want the work scheduled now.' If they accept it, I record the decision with a date. If they do not, the date moves or the scope does. What I would not do is quietly let it go or block the release on my own authority."

### "Explain eventual consistency to a finance director."

!!! example "Outline answer"
    "When you pay by card in a shop, your banking app might not show the payment for a few minutes. The payment has happened and will not be lost; the different systems just take a moment to catch up with each other. We are proposing the same thing here for stock levels. It lets the website keep taking orders even when the warehouse system is busy. The cost is that now and then we will sell an item that has just gone out of stock, and we will need a process to tell that customer. We estimate that would be a handful of orders a week, against avoiding outages during sales."

## Preparing your own examples

List six situations from your working life: a disagreement, a refusal, a failure, a difficult person, a decision under uncertainty, and something you are proud of. Most questions can be answered from one of those six with a change of emphasis. Write each as four bullet points using the four parts above, and say them aloud twice. Do not write scripts. Scripted answers are easy to spot and fall apart at the first follow-up.
