# A method for the design round

You cannot predict the scenario. You can decide in advance how you will spend the time. This chapter gives you seven steps and a time budget for each, so that when the problem arrives you can spend your attention on the answer.
{: .lede }

## The seven steps

<figure>
<svg viewBox="0 0 680 150" xmlns="http://www.w3.org/2000/svg" font-family="Inter, Arial, sans-serif">
  <g font-size="10.5" font-weight="700" fill="#ffffff" text-anchor="middle">
    <rect x="0"   y="20" width="76"  height="46" fill="#14213d"/><text x="38"  y="40">1 Clarify</text><text x="38"  y="55" font-weight="400" font-size="9.5">5 min</text>
    <rect x="78"  y="20" width="76"  height="46" fill="#14213d"/><text x="116" y="40">2 Qualify</text><text x="116" y="55" font-weight="400" font-size="9.5">5 min</text>
    <rect x="156" y="20" width="46"  height="46" fill="#14213d"/><text x="179" y="40">3</text><text x="179" y="55" font-weight="400" font-size="9.5">3 min</text>
    <rect x="204" y="20" width="152" height="46" fill="#1f5fd1"/><text x="280" y="40">4 Main flow</text><text x="280" y="55" font-weight="400" font-size="9.5">10 min</text>
    <rect x="358" y="20" width="182" height="46" fill="#1f5fd1"/><text x="449" y="40">5 Decide the hard parts</text><text x="449" y="55" font-weight="400" font-size="9.5">12 min</text>
    <rect x="542" y="20" width="76"  height="46" fill="#14213d"/><text x="580" y="40">6 Stress</text><text x="580" y="55" font-weight="400" font-size="9.5">5 min</text>
    <rect x="620" y="20" width="60"  height="46" fill="#14213d"/><text x="650" y="40">7 Sum up</text><text x="650" y="55" font-weight="400" font-size="9.5">3 min</text>
  </g>
  <g font-size="9.5" fill="#5b6676">
    <text x="179" y="82" text-anchor="middle">Context</text>
    <line x1="0" y1="104" x2="202" y2="104" stroke="#5b6676" stroke-width="1"/>
    <text x="101" y="120" text-anchor="middle">Understand before you design</text>
    <line x1="204" y1="104" x2="540" y2="104" stroke="#1f5fd1" stroke-width="1.5"/>
    <text x="372" y="120" text-anchor="middle" fill="#1f5fd1" font-weight="700">Where most of the marks are</text>
    <line x1="542" y1="104" x2="680" y2="104" stroke="#5b6676" stroke-width="1"/>
    <text x="611" y="120" text-anchor="middle">Test it and close</text>
  </g>
</svg>
<figcaption>A 45-minute design round. The steps take 43 minutes, which leaves two spare for a slow start or a late question. For 60 minutes, give the extra time to steps 4 and 5. For 30 minutes, cut every step by about a third and make only one or two decisions in step 5. A 90-minute round usually adds a second scenario or a long discussion: run the 60-minute version and keep the rest for their follow-up questions.</figcaption>
</figure>

### Step 1. Clarify the problem (5 minutes)

Say the problem back in your own words, then ask about purpose and scope. You are trying to learn what success looks like for the business and where the edges are.

- Who uses this, and what are they trying to get done?
- What is the business reason for doing it now?
- What exists today? Is this a new build, a replacement or an extension?
- What is in scope for this conversation, and what should I leave out?

Write the answers in a corner of the board under **Scope**. If the interviewer says "you decide", decide out loud: "I will assume this is a replacement for an existing system and that billing is out of scope. Tell me if that is wrong."

### Step 2. Qualify with numbers and constraints (5 minutes)

Now get the facts that will drive the design. Chapter 4 explains each one and the checklist template has the full set of questions. In an interview you only have time for the handful that matter most.

- **Scale.** How many users, transactions or devices? What does the peak look like?
- **Availability.** What happens to the business if this is down for an hour? For a day?
- **Speed.** Is anyone waiting for a response, and how long will they tolerate?
- **Data.** How sensitive is it, where must it live, and how long must it be kept?
- **Constraints.** Deadline, budget, team skills, mandated platforms, systems that cannot change.

Write these under **Requirements**. If you are not given a number, propose one and label it an assumption. A stated assumption is a strength; an unstated one is a hole.

!!! say "Proposing a number"
    "You have not given me volumes, so I will assume about a million orders a day, which is roughly twelve a second on average, and I will design for a peak of ten times that. I will revisit it if that is far off."

### Step 3. Draw the context (3 minutes)

Draw one box in the middle for the thing you are designing. Around it, draw the people who use it and the other systems it must talk to. Label every arrow with what flows along it. Do not draw anything inside the box yet.

This is the cheapest diagram you will ever draw and it does three jobs: it confirms the scope, it reveals integrations nobody mentioned, and it shows the interviewer you work from the outside in.

### Step 4. Walk the main flow (10 minutes)

Pick the single most important thing the system does and follow it from start to finish. As you go, open up the box and add the components the flow needs: the entry point, the services that do the work, where the data is stored, what is called outside.

Narrate as you draw. "A customer places an order through the web application. That calls the order service through an API gateway, which handles authentication. The order service writes the order to its database and publishes an event."

Keep components at the level of responsibility, not product. Say "a relational database" and "a message queue" first. Name a product only when the choice matters or the interviewer asks, and then explain why that one.

### Step 5. Decide the hard parts (12 minutes)

Every scenario has two or three decisions that determine whether the design works. Find them and spend your time there. They are usually where a requirement from step 2 collides with the simple design from step 4.

For each one, use the same four sentences:

1. **The decision.** "The question here is whether the order service calls inventory directly or through a queue."
2. **The options.** "I can see two realistic options, and possibly a third."
3. **The choice and the reason.** "I would use a queue, because the warehouse system is known to be slow at peak and I do not want orders to fail when it is."
4. **The cost.** "The price is that stock levels are slightly out of date, so I need a way to handle an order for something that has just sold out."

Write each decision in one line under **Decisions**. It gives the interviewers something easy to copy into their notes.

!!! tip "How to find the hard parts"
    Ask yourself: where is the most data, where is the least reliable dependency, where is the strictest requirement, and where do two teams or two organisations meet? The hard decisions are almost always at one of those four places.

### Step 6. Stress the design (5 minutes)

Attack your own design before they do. Go through these five in order and say one or two sentences on each.

- **Failure.** What happens when each major component is down? What is the single worst failure?
- **Security.** Who can reach what? How are users and services identified? Where is the sensitive data and how is it protected?
- **Scale.** What breaks first at ten times the load?
- **Operations.** How would the support team know it is unhealthy? How is it deployed and rolled back?
- **Cost.** What is the biggest line on the bill, and what would you do if asked to halve it?

Write real weaknesses under **Risks**. Naming the weakest point in your own design is one of the strongest things you can do.

### Step 7. Summarise and show the path (3 minutes)

Stop drawing and give a sixty-second summary: the problem, the shape of the solution, the two or three decisions and their trade-offs, the main risk. Then say what you would build first and what you have deliberately left for later.

!!! say "A summary that lands"
    "To recap: we need orders to keep flowing when the warehouse system is slow. I have separated order capture from fulfilment with a queue, kept orders in a relational store because consistency matters more than scale here, and put the public API behind a gateway. The main trade-off is that stock is eventually consistent, which I handle with a back-order path. The biggest risk is the warehouse integration, so I would prove that first with a thin end-to-end slice."

## What the board should look like at the end

<figure>
<svg viewBox="0 0 680 250" xmlns="http://www.w3.org/2000/svg" font-family="Inter, Arial, sans-serif" font-size="10">
  <rect x="1" y="1" width="678" height="248" fill="#ffffff" stroke="#14213d" stroke-width="1.5"/>
  <line x1="470" y1="1" x2="470" y2="249" stroke="#d9dee6" stroke-width="1"/>
  <text x="14" y="20" font-weight="700" fill="#5b6676" font-size="8.5" letter-spacing="1">DIAGRAM</text>
  <g fill="#f3f6fb" stroke="#14213d" stroke-width="1.1">
    <rect x="24"  y="92"  width="70" height="34" rx="3"/>
    <rect x="130" y="92"  width="78" height="34" rx="3"/>
    <rect x="246" y="52"  width="86" height="34" rx="3"/>
    <rect x="246" y="134" width="86" height="34" rx="3"/>
    <rect x="368" y="52"  width="80" height="34" rx="3"/>
    <rect x="368" y="134" width="80" height="34" rx="3"/>
  </g>
  <g text-anchor="middle" fill="#14213d">
    <text x="59"  y="113">Users</text>
    <text x="169" y="113">API gateway</text>
    <text x="289" y="73">Order service</text>
    <text x="289" y="155">Queue</text>
    <text x="408" y="73">Order DB</text>
    <text x="408" y="155">Warehouse</text>
  </g>
  <g stroke="#14213d" stroke-width="1.1" fill="none" marker-end="url(#a)">
    <line x1="94"  y1="109" x2="128" y2="109"/>
    <line x1="208" y1="102" x2="244" y2="76"/>
    <line x1="332" y1="69"  x2="366" y2="69"/>
    <line x1="289" y1="86"  x2="289" y2="132"/>
    <line x1="332" y1="151" x2="366" y2="151"/>
  </g>
  <defs><marker id="a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 z" fill="#14213d"/></marker></defs>
  <text x="24" y="212" fill="#5b6676" font-size="9">One diagram, built up box by box as you talk.</text>
  <g fill="#14213d">
    <text x="482" y="20" font-weight="700" fill="#1f5fd1" font-size="8.5" letter-spacing="1">SCOPE</text>
    <text x="482" y="34">Replace order capture. Billing out.</text>
    <text x="482" y="60" font-weight="700" fill="#1f5fd1" font-size="8.5" letter-spacing="1">REQUIREMENTS</text>
    <text x="482" y="74">1M orders/day, 10x peak (assumed)</text>
    <text x="482" y="88">99.9%, under 2 s to confirm</text>
    <text x="482" y="114" font-weight="700" fill="#1f5fd1" font-size="8.5" letter-spacing="1">DECISIONS</text>
    <text x="482" y="128">1. Queue to warehouse: resilience</text>
    <text x="482" y="142">2. Relational store: consistency</text>
    <text x="482" y="156">3. Gateway: one place for auth</text>
    <text x="482" y="182" font-weight="700" fill="#1f5fd1" font-size="8.5" letter-spacing="1">RISKS</text>
    <text x="482" y="196">Stock eventually consistent</text>
    <text x="482" y="210">Warehouse integration unproven</text>
  </g>
</svg>
<figcaption>Reserve a column for four short lists before you draw anything. It keeps you honest and gives the panel their notes.</figcaption>
</figure>

## When the interviewer pushes back

Challenges come in three kinds. Work out which one you are facing before you respond.

| Kind of challenge | What it sounds like | What to do |
|---|---|---|
| A new constraint | "What if this had to work in two countries with separate data rules?" | Thank them, say what changes and what stays, and redraw only the affected part. They are testing adaptability. |
| A test of conviction | "Why not just use one big database?" | Take the alternative seriously, say when it would be the right answer, and explain why it is not here. Do not cave and do not dig in. |
| You are actually wrong | "That queue would lose the ordering you said you needed." | Say so plainly, fix it, move on. "You are right, that breaks the ordering requirement. Let me change that." |

Changing your mind for a good reason scores well. Changing it only because someone senior frowned scores badly. So does defending a mistake.

## When you are stuck

It happens to everyone. Use one of these, out loud.

- Go back to the requirements list and read it again. The next step is usually to address one of them.
- Simplify. "Let me first design this for a single region and a tenth of the load, then see what breaks."
- Ask. "I can see two directions here. Is there one you would prefer I explore?" Do this once or twice. More than that looks like needing direction.

## Seven ways candidates lose the design round

1. Drawing before asking anything.
2. Naming products instead of responsibilities, then being unable to say why that product.
3. Designing for a scale nobody asked for and ignoring the scale they did.
4. Presenting one option as if no alternative existed.
5. Leaving out data: where it lives, who owns it, how it moves.
6. Never mentioning failure, security, operations or cost.
7. Running out of time with no summary.

Each has a step in the method that prevents it.

## Scoring your own practice

After each timed practice round, score yourself on the seven steps. The scale is this guide's own, not one that employers use, and its job is to show you where to spend the next session.

| Step | 0 | 1 | 2 |
|---|---|---|---|
| 1&nbsp;Clarify | Started designing without asking | Asked, but missed the business reason or the scope | Restated the problem and wrote scope down |
| 2&nbsp;Qualify | No numbers | Some numbers, or assumptions left unstated | Scale, availability, speed, data and constraints written down, assumptions labelled |
| 3&nbsp;Context | No context diagram | Users and systems drawn, arrows unlabelled | Every user, system and flow labelled before opening the box |
| 4&nbsp;Main&nbsp;flow | A pile of components with no flow | Flow walked, but in product names | One flow followed end to end, components named by responsibility |
| 5&nbsp;Decide | One design presented as the only one | Options named, but no cost stated | Two or three decisions, each with options, choice, reason and cost |
| 6&nbsp;Stress | Not done | Two or three of the five covered | Failure, security, scale, operations and cost each addressed, weakest point named |
| 7&nbsp;Sum&nbsp;up | Ran out of time | A summary without trade-offs or next step | Sixty seconds: problem, shape, decisions, risk, what to build first |

Out of 14. A zero on any step is the thing to fix next, whatever the total. If you recorded yourself, score from the recording, not from memory.
