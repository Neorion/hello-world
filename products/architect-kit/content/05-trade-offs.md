# Ten trade-offs you must be able to argue both ways

Interviewers like these because there is no right answer, only a right answer for a given situation. For each one, be able to say when you would pick either side and what you would give up.
{: .lede }

Use the same shape every time: **"It depends on X. If X, I would choose A because of this benefit, and accept this cost. If not, B."** The words "it depends" are only weak when nothing follows them.

## 1. Build or buy

| Leans towards buying (or using a managed service) | Leans towards building |
|---|---|
| The capability is common to many organisations: payroll, email, identity, CRM | The capability is how the organisation competes or is truly unusual |
| The team is small or the deadline is close | You have, and can keep, the people to build and maintain it |
| A product fits most of the need without heavy customisation | Products would need so much customisation that upgrades become painful |
| Running it yourself adds risk without adding value | Licence cost at your scale outweighs the cost of a team |

**What you give up.** Buying trades control for speed: you accept the vendor's roadmap, pricing and limits. Building trades speed for control: you own every defect and every upgrade for the life of the system.

**Strong answers mention** total cost over several years, exit cost if the vendor fails or is replaced, and where the product would have to be bent to fit.

## 2. One deployable application or many services

| Leans towards a single (modular) application | Leans towards separate services |
|---|---|
| One team, or a few teams that coordinate easily | Many teams that need to release independently |
| The domain is still being understood and boundaries will move | Boundaries are stable and well understood |
| Operational maturity is limited: little automation or monitoring | Strong automation, monitoring and on-call practice already exist |
| Parts of the system have similar load and availability needs | Parts differ sharply in load, availability or technology needs |

**What you give up.** Separate services buy independent release and scaling, and charge for it in network calls, distributed failure, data that can no longer be joined in one query, and more to operate. A single application is simpler to build, test and run, and becomes harder to change as teams and code grow.

**Strong answers mention** that team structure usually decides this more than technology does, and that a well-modularised single application can be split later, whereas merging badly split services is hard.

!!! warn "The answer that fails"
    "Microservices, because they scale." Scaling is rarely the reason, most systems never need it at that level, and it shows the choice was made before the problem was understood.

## 3. Synchronous call or asynchronous message

| Leans towards a direct, synchronous call | Leans towards a queue or event |
|---|---|
| The caller needs the answer to continue | The caller only needs to know the request was accepted |
| The dependency is fast and reliable | The dependency is slow, unreliable or sometimes offline |
| Simplicity and easy tracing matter most | Load arrives in bursts that need smoothing out |
| A wrong or stale answer is unacceptable | Several consumers need to react to the same thing |

**What you give up.** Asynchronous flows buy resilience and decoupling. The cost is eventual consistency, harder debugging, and the need to handle duplicates, ordering and messages that repeatedly fail.

**Strong answers mention** making consumers safe to run twice with the same message (idempotent), what happens to messages that cannot be processed, and how a user is told the outcome of something that finished later.

## 4. Relational or non-relational data store

| Leans towards a relational database | Leans towards a non-relational store |
|---|---|
| Data is structured with relationships that are queried in many ways | Access patterns are few, known in advance and keyed |
| Transactions across several records must be all-or-nothing | Very high write volume or very large data that must spread across machines |
| Reporting and ad hoc queries are needed | The shape of each record varies or changes often |
| Scale fits on one primary server with read replicas, which covers most systems | The data has a natural special shape: documents, time series, graphs, key-value |

**What you give up.** Relational stores give flexible querying and strong consistency, and are harder to scale for writes beyond one machine. Non-relational stores scale out and suit their particular shape, and push work onto the application: joins, consistency and new query patterns become your problem.

**Strong answers mention** that "non-relational" is several different families, that the access pattern should drive the choice, and that using more than one kind of store is normal but each one adds operational cost.

## 5. One region or several

| Leans towards a single region, multiple zones | Leans towards multiple regions |
|---|---|
| The availability target can be met by surviving the loss of one data centre | The business cannot tolerate a regional outage |
| Users are concentrated in one geography | Users are spread globally and latency matters |
| Data residency rules require or allow one location | Data residency rules require data to stay in several separate jurisdictions |
| The team is not yet ready to run a distributed deployment | Budget and skills exist to test failover regularly |

**What you give up.** Multiple regions buy resilience and reach, and cost roughly a second environment plus the hard part: keeping data consistent between them. Active in two places at once is far harder than a standby that is switched to.

**Strong answers mention** which data is replicated and how, how traffic is redirected, and that a failover which is never rehearsed should be assumed not to work.

## 6. Managed service or run it yourself

| Leans towards a managed service | Leans towards running it yourself |
|---|---|
| The team would rather spend time on the product than on patching | A specific version, configuration or extension is required that the service lacks |
| Standard usage that fits the service's limits | Cost at very large, steady scale favours owned capacity |
| Faster start and built-in backup, scaling and failover are valued | Regulation or policy restricts where and how it may run |
| Skills to operate it well in-house are scarce | Portability between providers is a hard requirement |

**What you give up.** Managed services trade money and some lock-in for less operational work. Running it yourself gives control and portability and requires people, on-call cover and discipline.

**Strong answers mention** the cost of the people as well as the bill, and checking that the managed service offers the exact product, version and features the application relies on.

## 7. Batch or streaming

| Leans towards batch | Leans towards streaming |
|---|---|
| The business acts on the data daily or hourly | Someone or something must react within seconds or minutes |
| Sources can only provide periodic extracts | Sources can emit events as things happen |
| Completeness and reconciliation matter more than speed | Data loses value quickly with age |
| Simpler to build, test and rerun | The cost of late action is high: fraud, safety, outages |

**What you give up.** Streaming gives freshness and costs complexity: late and out-of-order data, exactly-once concerns, always-on infrastructure. Batch is simple and reliable and always out of date by its interval.

**Strong answers mention** asking who acts on the data and how quickly. If nobody acts on it faster than daily, real time is an expense with no return.

## 8. Point-to-point integration or an integration layer

| Leans towards direct integration | Leans towards a shared layer (API gateway, integration platform, event backbone) |
|---|---|
| A small number of systems and connections | Many systems, with the same data needed in several places |
| Each integration is unique | Common needs recur: security, throttling, transformation, monitoring |
| Speed of delivery for one project is the priority | Systems are expected to be replaced, and consumers should not notice |
| No team exists to own a shared platform | A team can own and run the shared layer |

**What you give up.** Direct connections are quick to build and become a tangle as they multiply: with ten systems there are up to forty-five possible pairs. A shared layer brings consistency and insulation from change, and can become a bottleneck or a single point of failure if it is badly run or holds business logic that belongs in the systems.

**Strong answers mention** who will own and fund the shared layer, and keeping business rules out of it.

## 9. Migrate in one cut-over or in stages

| Leans towards a single cut-over | Leans towards a staged migration |
|---|---|
| The system is small or cannot sensibly be split | The system can be divided by function, customer group or geography |
| Running old and new together would be costly or impossible | The business cannot tolerate a long outage or a failed weekend |
| A quiet period exists for the switch and a rollback is practical | Confidence needs to be built gradually with real traffic |
| Data cannot easily be kept in step between old and new | Data synchronisation between old and new is feasible |

**What you give up.** A single cut-over is simpler and shorter, with one large risk concentrated in one moment. Staged migration spreads the risk and lengthens the period of running two systems, which is expensive and tiring. A common staged approach routes requests through a layer in front of the old system and moves functions behind it one at a time until the old system can be switched off.

**Strong answers mention** the rollback plan, how data is reconciled, and a firm date for decommissioning the old system so the transition does not become permanent.

## 10. Standardise or let teams choose

| Leans towards standardising | Leans towards local choice |
|---|---|
| Many teams, shared support, staff who move between teams | Few teams with deep and different expertise |
| Security and compliance need consistent controls | A team's problem is unusual and standard tools fit badly |
| Purchasing power and skills benefit from concentration | Speed of experimentation matters more than efficiency |
| Operations cannot support a wide variety of technology | Each team runs what it builds, end to end |

**What you give up.** Standards reduce cost and risk across an organisation and can slow individual teams or force a poor fit. Freedom speeds teams up and leaves the organisation with more technology than it can maintain.

**Strong answers mention** a middle path: a small set of supported defaults, with a clear and quick way to get an exception approved when there is a reason.

## How to practise these

Pick one pair a day. Set a timer for two minutes and argue for the left-hand side aloud, as if persuading a sceptical colleague. Reset it and argue for the right-hand side. Then describe one real situation from your own experience and say which way it went and why. If you can do that for all ten, you can handle most of what a design round will ask.
