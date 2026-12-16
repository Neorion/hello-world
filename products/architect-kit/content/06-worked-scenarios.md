# Three worked scenarios

Each scenario below is worked through with the seven steps from Chapter 3. Read the prompt, cover the rest of the page, and try it yourself for twenty minutes before reading on. Your answer does not need to match. What matters is that every choice has a reason and a stated cost.
{: .lede }

The interviewer's answers in step 1 and 2 are invented for the example. In a real interview you would get different ones, and a different design would follow. That is the lesson.

## Scenario 1. Moving a legacy system to the cloud

!!! example "The prompt"
    "A retailer's order management system runs in its own data centre on a single large database server. The data centre lease ends in twelve months and will not be renewed. Design the target solution and how you would get there."

### Steps 1 and 2: what to ask

| Question | Why you ask it | Answer given for this example |
|---|---|---|
| Is the goal only to leave the data centre, or to modernise as well? | It sets the ambition. Mixing the two is the biggest risk. | Leaving is mandatory. Modernising is welcome but not at the cost of the date. |
| How many orders, and what does the peak look like? | Sizing, and whether elastic capacity has value. | About 20,000 a day, five times that during sales events. |
| How long can it be offline for the move? | Decides the migration approach. | A few hours overnight is acceptable. A lost trading day is not. |
| What does it integrate with? | Hidden dependencies sink migrations. | Around fifteen systems: warehouse, payments, finance, and nightly file transfers. |
| Is the software bespoke or a product? Who can change it? | Whether refactoring is even possible. | Bespoke, a small in-house team maintains it. |
| Any payment card or personal data? | Compliance scope in the new environment. | Customer personal data, yes. Card data is held by the payment provider. |

### Step 3: context

The order system sits in the middle. Around it: customers through the website, store staff, the warehouse system, the payment provider, finance, and a set of file-based feeds. Half of these stay in the data centre for now or belong to other companies, so connectivity between the cloud and the old site is part of the design.

### Steps 4 and 5: the design and its decisions

<figure>
<svg viewBox="0 0 680 262" xmlns="http://www.w3.org/2000/svg" font-family="Inter, Arial, sans-serif" font-size="10">
  <defs><marker id="b" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 z" fill="#14213d"/></marker></defs>
  <rect x="1" y="26" width="250" height="234" fill="#f7f8fa" stroke="#9aa5b4" stroke-dasharray="5 4"/>
  <text x="12" y="44" font-weight="700" font-size="8.5" letter-spacing="1" fill="#5b6676">EXISTING DATA CENTRE</text>
  <rect x="400" y="26" width="279" height="234" fill="#f3f6fb" stroke="#1f5fd1"/>
  <text x="412" y="44" font-weight="700" font-size="8.5" letter-spacing="1" fill="#1f5fd1">CLOUD, TWO ZONES</text>
  <g fill="#ffffff" stroke="#14213d" stroke-width="1.1">
    <rect x="24"  y="62"  width="120" height="36" rx="3"/>
    <rect x="24"  y="124" width="120" height="36" rx="3"/>
    <rect x="24"  y="200" width="204" height="40" rx="3"/>
    <rect x="424" y="62"  width="232" height="36" rx="3"/>
    <rect x="424" y="124" width="232" height="36" rx="3"/>
    <rect x="424" y="200" width="232" height="40" rx="3"/>
  </g>
  <g text-anchor="middle" fill="#14213d">
    <text x="84"  y="84">Order application</text>
    <text x="84"  y="146">Database server</text>
    <text x="126" y="217">Warehouse, finance and</text>
    <text x="126" y="230">file feeds (stay for now)</text>
    <text x="540" y="84">Order application, load balanced</text>
    <text x="540" y="146">Managed database, with standby</text>
    <text x="540" y="217">Integration endpoints kept at</text>
    <text x="540" y="230">the same names and formats</text>
  </g>
  <g stroke="#14213d" stroke-width="1.1" fill="none" marker-end="url(#b)">
    <line x1="84" y1="98" x2="84" y2="122"/>
    <line x1="540" y1="98" x2="540" y2="122"/>
  </g>
  <line x1="144" y1="142" x2="422" y2="142" stroke="#1f5fd1" stroke-width="1.6" marker-end="url(#b)"/>
  <text x="326" y="134" text-anchor="middle" fill="#1f5fd1" font-weight="700">Continuous replication</text>
  <line x1="228" y1="220" x2="422" y2="220" stroke="#14213d" stroke-width="1.1" stroke-dasharray="4 3"/>
  <text x="326" y="212" text-anchor="middle" fill="#14213d">Private network link</text>
  <text x="326" y="16" text-anchor="middle" fill="#5b6676" font-size="9">Before cut-over the old site serves users. After cut-over the cloud does, and the link carries integration traffic.</text>
</svg>
<figcaption>Scenario 1: target state and the migration path between old and new.</figcaption>
</figure>

**Decision 1: how much to change during the move.** The options are to move it as it is onto virtual machines, to move it with modest changes such as a managed database, or to rewrite it for the cloud. I would move it with modest changes. The date cannot slip, the team is small, and a rewrite in parallel with a deadline is how migrations fail. A managed database removes the single server as a point of failure and gives backups and a standby without much application change. *The cost:* we carry the old application design into the cloud and pay for it there, and the benefits of modernising come later.

**Decision 2: how to cut over.** A single switch or a staged move? The application has one database and cannot be split by function without rewriting, so I would use a single cut-over, made safe by continuous replication from the old database to the new one and at least two full rehearsals. On the night: stop writes, let replication catch up, verify counts and checksums, repoint users and integrations, test, and open. *The cost:* one concentrated risk. I reduce it with rehearsals and a rollback that stays available until new orders have been taken in the cloud. After that point, rolling back means losing or replaying data, so the go or no-go decision has to be made before reopening.

**Decision 3: what to do about fifteen integrations.** Change them all to modern interfaces, or keep them stable? I would keep every interface the same: same names, same formats, same schedules, with a private network link back to the old site for systems that have not moved. *The cost:* some unattractive file transfers survive, and traffic between cloud and data centre adds delay and a dependency on the link. It keeps fifteen other teams off the critical path.

### Step 6: stress it

- **Failure.** The database standby covers the loss of one zone. The private link is now critical, so it needs a second path.
- **Security.** Personal data is encrypted at rest and in transit. Access moves to named identities with least privilege, not shared accounts carried over from the old system.
- **Scale.** Sales peaks are handled by adding application instances. The database is sized for peak, since it scales less easily.
- **Operations.** Monitoring and alerting must be ready before cut-over, not after.
- **Cost.** Running both environments during the transition is the largest avoidable cost, so the old one needs a firm switch-off date.

**The biggest risk** is dependencies nobody has documented: an address typed into a configuration file, a report that reads the database directly, a scheduled job on a forgotten server. I would spend the first weeks finding them, using network traffic records as well as interviews, because people forget and logs do not.

### Step 7: the summary

!!! say "Sixty seconds"
    "The fixed point is the lease date, so I have optimised for a safe exit, not a perfect target. The application moves largely unchanged onto load-balanced instances in two zones, the database moves to a managed service with a standby, and all fifteen integrations keep their current interfaces over a private link. Cut-over is a single rehearsed event using continuous replication, with rollback available until we reopen. The trade-off is that we defer modernisation. The main risk is undocumented dependencies, so discovery comes first. Once we are out, I would look at separating the parts that change most often."

---

## Scenario 2. One view of the customer after an acquisition

!!! example "The prompt"
    "We have bought a smaller competitor. Each company has its own customer relationship and billing systems. The sales director wants a single view of every customer within six months. Full consolidation of the systems will take years. What do you propose?"

### Steps 1 and 2: what to ask

| Question | Why you ask it | Answer given for this example |
|---|---|---|
| What will people do with the single view? | "Single view" means different things. Reading is far easier than editing. | Account managers need to see everything a customer holds with either company before a call. |
| How fresh must it be? | Seconds, hours and days lead to different designs. | Same day is fine. Within the hour would be good. |
| How many customers, and how many are shared? | Sizes the matching problem. | About 400,000 and 60,000. Perhaps a fifth of the smaller base overlaps. |
| Is there a common identifier? | Matching is the hard part. | No. Company registration numbers for some business customers, otherwise names and addresses. |
| Who owns customer data, and can it legally be combined? | Privacy terms may not allow it. | Legal has confirmed it can be combined for account management. Marketing consent stays separate. |
| Can either system be changed? | Constraints on the sources. | One is a cloud product with good interfaces. The other is older and hosted in-house. |

### Steps 4 and 5: the design and its decisions

<figure>
<svg viewBox="0 0 680 232" xmlns="http://www.w3.org/2000/svg" font-family="Inter, Arial, sans-serif" font-size="10">
  <defs><marker id="c" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 z" fill="#14213d"/></marker></defs>
  <g fill="#ffffff" stroke="#14213d" stroke-width="1.1">
    <rect x="1"   y="20"  width="150" height="44" rx="3"/>
    <rect x="1"   y="150" width="150" height="44" rx="3"/>
    <rect x="212" y="84"  width="118" height="46" rx="3"/>
    <rect x="530" y="84"  width="149" height="46" rx="3"/>
    <rect x="378" y="176" width="118" height="40" rx="3"/>
  </g>
  <rect x="378" y="64" width="118" height="86" rx="3" fill="#f3f6fb" stroke="#1f5fd1" stroke-width="1.6"/>
  <g text-anchor="middle" fill="#14213d">
    <text x="76"  y="39">Company A</text><text x="76" y="53">CRM and billing</text>
    <text x="76"  y="169">Company B</text><text x="76" y="183">CRM and billing</text>
    <text x="271" y="104">Change feeds</text><text x="271" y="118">and extracts</text>
    <text x="437" y="92" font-weight="700" fill="#1f5fd1">Customer hub</text>
    <text x="437" y="108">match and link,</text><text x="437" y="121">read-only copy</text>
    <text x="604" y="104">Customer view for</text><text x="604" y="118">account managers</text>
    <text x="437" y="193">Review queue for</text><text x="437" y="206">uncertain matches</text>
  </g>
  <g stroke="#14213d" stroke-width="1.1" fill="none" marker-end="url(#c)">
    <line x1="151" y1="48"  x2="212" y2="92"/>
    <line x1="151" y1="166" x2="212" y2="122"/>
    <line x1="330" y1="107" x2="376" y2="107"/>
    <line x1="496" y1="107" x2="528" y2="107"/>
    <line x1="437" y1="150" x2="437" y2="174"/>
  </g>
  <text x="76" y="110" text-anchor="middle" fill="#5b6676" font-size="9">Both remain the</text>
  <text x="76" y="122" text-anchor="middle" fill="#5b6676" font-size="9">systems of record</text>
</svg>
<figcaption>Scenario 2: data flows one way, from the two source systems into a read-only hub.</figcaption>
</figure>

**Decision 1: the overall approach.** Four options are realistic.

| Option | For | Against |
|---|---|---|
| Migrate the smaller company into the larger CRM now | One system, no new platform | Not achievable in six months alongside billing; high disruption to a newly acquired team |
| Synchronise the two systems in both directions | Each team keeps its own tool with full data | Two-way sync creates conflicts and loops; two data models to reconcile forever |
| Query both systems live when a user opens a customer | Always current, no copy of data | Only as fast and available as the slower system; matching must happen on every request |
| Copy data from both into a read-only hub that matches and links records | Achievable in the time, sources untouched, matching done once | Another system to run; data is slightly behind; not editable |

I would build the read-only hub. The need is to *see* the customer, the freshness target is hours, and neither source has to change its behaviour. *The cost:* a new component with its own running costs, and data that is up to an hour old.

**Decision 2: how records are matched.** With no shared identifier, I would match in tiers: exact match on registration number where present, then strong combinations such as normalised name plus postcode, and send uncertain cases to a person. Links are stored in the hub and never written back to the sources. *The cost:* someone has to own the review queue. I would ask who that is before building it, because unowned data quality work does not get done.

**Decision 3: how data gets in.** The modern system publishes changes through its interfaces. The older one may only support scheduled extracts. I would accept both and not hold the project up to make them the same. *The cost:* the two halves of the view have different freshness, which the screen should show.

### Step 6: stress it

- **Failure.** If the hub is down, account managers fall back to the two source systems. Nothing transactional depends on it.
- **Security.** The hub concentrates customer data from two companies, so access is by role, every lookup is logged, and marketing consent flags travel with the record.
- **Scale.** Under half a million customers is small. A single relational database is enough.
- **Operations.** The measure to watch is match quality: how many records are linked, unlinked and queued.
- **Cost.** Modest. The expensive part is the people resolving matches.

**The biggest risk** is not technical. It is that "single view" quietly grows into "single place to edit". I would agree in writing that version one is read-only.

### Step 7: the summary

!!! say "Sixty seconds"
    "The ask is visibility in six months, not consolidation. I would leave both sets of systems as the systems of record and feed a read-only customer hub that matches and links records, with a human review queue for uncertain matches. Account managers get one screen showing everything a customer holds. The trade-offs are an extra component and data up to an hour old. The main risk is scope growing from viewing to editing. The hub is not wasted when consolidation does happen: its matched records become the starting point for the migration."

---

## Scenario 3. Telemetry and alerting for field equipment

!!! example "The prompt"
    "We operate 50,000 pieces of equipment in the field. Each reports sensor readings. Operators need an alert within 30 seconds when a reading crosses a threshold, and we must keep the history for seven years for reporting. Design the platform."

### Steps 1 and 2: what to ask

| Question | Why you ask it | Answer given for this example |
|---|---|---|
| How often does each device report, and how big is a reading? | Everything is sized from this. | Every ten seconds, about 200 bytes. |
| Are the alerts for operational efficiency or for safety? | Safety functions do not belong on a general IT platform. | Operational. Safety shutdown is handled locally by the equipment's own control system. |
| How reliable is connectivity? | Decides buffering and ordering behaviour. | Mostly mobile network. Devices can be offline for minutes, sometimes hours. |
| Who uses the seven years of history, and how? | Decides how old data is stored. | Engineers run monthly and yearly analyses. Nobody needs old data instantly. |
| Can the devices be changed? | Protocol and security options. | New firmware is possible. Each device can hold its own credentials. |

**The sizing, done aloud.** 50,000 devices every ten seconds is 5,000 readings a second. That is about 430 million a day. At 200 bytes each that is roughly 86 GB a day, about 31 TB a year, and about 220 TB over seven years before compression. Two conclusions: ingestion is a steady, significant stream, and seven years cannot sit in an expensive database.

### Steps 4 and 5: the design and its decisions

<figure>
<svg viewBox="0 0 680 236" xmlns="http://www.w3.org/2000/svg" font-family="Inter, Arial, sans-serif" font-size="10">
  <defs><marker id="d" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 z" fill="#14213d"/></marker></defs>
  <g fill="#ffffff" stroke="#14213d" stroke-width="1.1">
    <rect x="1"   y="94"  width="92"  height="46" rx="3"/>
    <rect x="124" y="94"  width="104" height="46" rx="3"/>
    <rect x="410" y="14"  width="120" height="42" rx="3"/>
    <rect x="566" y="14"  width="113" height="42" rx="3"/>
    <rect x="410" y="96"  width="120" height="42" rx="3"/>
    <rect x="566" y="96"  width="113" height="42" rx="3"/>
    <rect x="410" y="178" width="120" height="42" rx="3"/>
    <rect x="566" y="178" width="113" height="42" rx="3"/>
  </g>
  <rect x="260" y="84" width="118" height="66" rx="3" fill="#f3f6fb" stroke="#1f5fd1" stroke-width="1.6"/>
  <g text-anchor="middle" fill="#14213d">
    <text x="47"  y="113">50,000</text><text x="47" y="127">devices</text>
    <text x="176" y="113">Ingestion</text><text x="176" y="127">gateway</text>
    <text x="319" y="106" font-weight="700" fill="#1f5fd1">Durable stream</text>
    <text x="319" y="121">keeps readings</text><text x="319" y="134">for several days</text>
    <text x="470" y="32">Alert rules</text><text x="470" y="46">on the stream</text>
    <text x="622" y="32">Operators:</text><text x="622" y="46">alerts</text>
    <text x="470" y="114">Time-series store,</text><text x="470" y="128">last 90 days</text>
    <text x="622" y="114">Operators:</text><text x="622" y="128">dashboards</text>
    <text x="470" y="196">Archive files,</text><text x="470" y="210">seven years</text>
    <text x="622" y="196">Engineers:</text><text x="622" y="210">analysis</text>
  </g>
  <g stroke="#14213d" stroke-width="1.1" fill="none" marker-end="url(#d)">
    <line x1="93"  y1="117" x2="122" y2="117"/>
    <line x1="228" y1="117" x2="258" y2="117"/>
    <line x1="378" y1="100" x2="408" y2="42"/>
    <line x1="378" y1="117" x2="408" y2="117"/>
    <line x1="378" y1="134" x2="408" y2="192"/>
    <line x1="530" y1="35"  x2="564" y2="35"/>
    <line x1="530" y1="117" x2="564" y2="117"/>
    <line x1="530" y1="199" x2="564" y2="199"/>
  </g>
</svg>
<figcaption>Scenario 3: one stream in, three independent consumers out. Each can fail or fall behind without affecting the others.</figcaption>
</figure>

**Decision 1: put a durable stream between ingestion and everything else.** The alternative is for the gateway to write straight into a database and for alerting to query it. I would use a stream that stores readings for several days and lets several consumers read independently. It absorbs bursts when devices reconnect and send their backlog, it lets the alerting path keep working if storage is slow, and it lets me replay data after fixing a bug. *The cost:* one more piece of infrastructure, and consumers must cope with seeing a reading twice.

**Decision 2: evaluate alerts on the stream, not by polling storage.** The 30-second target covers the whole journey from sensor to screen. Checking each reading as it arrives uses a second or two of that. Polling a database every few seconds would also work at this size, and is simpler, but it ties alerting to the health of the database. *The cost:* stream processing is harder to test, and rules that look across time, such as "above the threshold for five minutes", need care with late and out-of-order readings.

**Decision 3: two tiers of storage.** Recent data, say 90 days, goes in a time-series database for fast dashboards. Everything also goes to low-cost file storage in a compressed, column-based format, organised by date, where analysis tools can query it directly. *The cost:* two places to look, and queries that span the boundary need thought. Keeping 220 TB in a fast database would cost many times more for speed nobody asked for.

**Decision 4: identify every device individually.** Each device has its own credential, so one compromised or misbehaving device can be cut off without touching the rest. *The cost:* a process for issuing, rotating and revoking 50,000 credentials.

### Step 6: stress it

- **Failure.** If alerting stops, operators must be told that alerting has stopped. A silent failure is the worst case, so the alerting path gets its own heartbeat check.
- **Offline devices.** They buffer locally and send readings with the original time when they reconnect. Alert rules use the reading's time, not the arrival time, and a device that has gone silent is itself an alert.
- **Security.** Devices can only send, never receive commands, through this path. That keeps the platform from becoming a route into the equipment.
- **Scale.** Doubling the fleet means more stream partitions and more consumers. Nothing has to be redesigned.
- **Cost.** Storage dominates. Compression and deleting on schedule at seven years are the levers.

**The point worth making unprompted:** I asked whether the alerts were for safety, and designed on the answer that they are not. If they were, a 30-second alert through a mobile network and a cloud platform would be the wrong tool, and the function would belong in the local control system.

### Step 7: the summary

!!! say "Sixty seconds"
    "At 5,000 readings a second this is a streaming problem with a cheap storage problem behind it. Devices send to a gateway, which writes to a durable stream. Three consumers read from it independently: alert rules that notify operators within seconds, a time-series store holding 90 days for dashboards, and a compressed archive for the seven-year history. The trade-offs are more moving parts and handling duplicate and late readings. The main risk is alerting failing silently, so it has its own monitoring. I would build ingestion and one alert rule end to end first and prove the 30 seconds with real devices."

## What the three scenarios have in common

In each one the design came from the answers to a handful of questions, not from a favourite pattern. Change the answers and the designs change: a movable deadline in Scenario 1 opens the door to refactoring; a need to edit in Scenario 2 rules out the read-only hub; safety alerts in Scenario 3 move the function out of the platform. When you practise, change one answer and redo the design. That is exactly what interviewers do when they say "now suppose".
