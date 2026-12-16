# Technical question bank

Sixty-four questions that come up in architect interviews, grouped by area. They are not here to be memorised. For each one, the right-hand column lists what a strong answer covers. Cover that column, answer aloud in about a minute, then compare.
{: .lede }

Mark each question as you go: solid, shaky or blank. Spend your study time on the shaky ones. A blank in an area the role does not need can be left as it is, as long as you can say so honestly.

## Design fundamentals

| Question | A strong answer covers |
|---|---|
| What is the difference between scaling up and scaling out? | Bigger machine versus more machines; scaling up is simple but has a ceiling and one point of failure; scaling out needs stateless design or data partitioning |
| What makes a service stateless, and why does it matter? | No client-specific data held in the instance between requests; any instance can serve any request, which enables load balancing, scaling and replacement |
| What does a load balancer do, and what can go wrong? | Spreads requests across healthy instances using health checks; issues include sessions tied to one instance, poor health checks, and the balancer itself being a single point of failure |
| Where would you use a cache, and what are the risks? | In front of slow or expensive reads that change rarely; risks are stale data, invalidation, a rush of requests when the cache is empty, and hiding a slow source |
| What is idempotency and where do you need it? | Doing the same operation twice has the same effect as once; needed wherever retries or duplicate messages can occur, such as payments and message consumers |
| Explain the trade-off between consistency and availability in a distributed system. | When parts of a system cannot communicate, it must either refuse some requests or risk giving differing answers; which is right depends on the business impact of each |
| What is eventual consistency? Give an example where it is acceptable and one where it is not. | Copies converge after a short delay; fine for a product catalogue or a social feed, not for an account balance check before a withdrawal |
| How do you find and remove a single point of failure? | Trace a request end to end and ask what happens if each element is lost; add redundancy, failover or graceful degradation; include people and processes |

## Integration and APIs

| Question | A strong answer covers |
|---|---|
| When would you choose messaging over a direct API call? | Slow or unreliable receiver, bursty load, several consumers, no need for an immediate answer; with the costs of delay and complexity |
| What is the difference between a queue and a publish-subscribe topic? | A queue delivers each message to one consumer, sharing work; a topic delivers each message to every subscriber, spreading information |
| How do you handle a message that keeps failing? | Limited retries with increasing delay, then move it to a separate holding queue, alert, and have a way to inspect and replay it |
| How do you version an API without breaking consumers? | Add, do not change or remove; version when a breaking change is unavoidable; run old and new side by side; publish a retirement date; know who your consumers are |
| What does an API gateway give you? | One entry point for authentication, rate limiting, routing and monitoring; risk of becoming a bottleneck or collecting business logic |
| How do you keep data consistent across services without a shared transaction? | A sequence of local steps with compensating actions if a later step fails; reliable event publishing; reconciliation; accepting brief inconsistency |
| How would you integrate with a system that only supports nightly file transfers? | Accept the limit; validate and reconcile each file; make loads repeatable; decide what users see before the file arrives; wrap it so it can be replaced later |
| What is the difference between orchestration and choreography? | A central coordinator directing steps versus services reacting to each other's events; visibility and control versus loose coupling |

## Data

| Question | A strong answer covers |
|---|---|
| How do you choose a data store? | Start from access patterns, consistency needs, volume and growth, and the team's skills; avoid adding a new kind of store without a clear reason |
| What is the difference between a transactional and an analytical database? | Many small reads and writes of current records versus large scans and aggregations over history; different storage layouts suit each |
| What is partitioning (sharding) and what problems does it bring? | Splitting data across machines by a key; issues are choosing the key, uneven partitions, queries that cross partitions, and rebalancing |
| What is replication used for, and what is replication lag? | Availability and read scaling; copies can be briefly behind the primary, so a user may not see what they just wrote |
| How would you move a large database with minimal downtime? | Initial bulk copy, continuous replication of changes, verification, a short freeze, switch, and a rollback plan; rehearsed |
| How do you approach master data, such as customer or product, held in several systems? | Agree which system owns each attribute; match and link records; decide between a central reference copy and synchronisation; assign data ownership to people |
| How do you design for data retention and deletion? | Know the legal periods and the right to erasure; classify data; automate expiry; remember backups, logs, analytics copies and third parties |
| What is the difference between a data warehouse and a data lake? | Structured, modelled data for defined reporting versus raw data of any shape kept cheaply for later use; many organisations combine the two |

## Cloud and infrastructure

| Question | A strong answer covers |
|---|---|
| What are the main reasons to move to cloud, and the main reasons not to? | Speed, elasticity, managed services, less hardware to own; against: steady predictable loads that are cheaper owned, latency to on-site equipment, regulation, skills |
| What is the difference between a region and an availability zone? | A region is a geographic area; zones are separate data centres within it; spread across zones for resilience, across regions for disaster recovery or reach |
| Virtual machines, containers or serverless functions: how do you choose? | Control and compatibility versus density and portability versus no servers to manage and pay-per-use; consider workload shape, start-up time, team skills and limits |
| What is infrastructure as code and why does it matter? | Environments defined in version-controlled files; repeatable, reviewable, recoverable; no drift between environments |
| How would you connect a data centre to a cloud environment? | Encrypted tunnel over the internet or a dedicated private link; redundancy, bandwidth, routing, name resolution and where the security boundary sits |
| What does autoscaling need in order to work well? | Stateless instances, a meaningful metric, fast start-up, sensible upper and lower limits, and dependencies that can also cope |
| What is a content delivery network and when is it worth it? | Copies of content served from locations near users; worthwhile for static or cacheable content with a widely spread audience |
| How do you avoid being locked in to a cloud provider, and should you try? | Lock-in is a cost to weigh, not something to eliminate; use open interfaces where cheap, accept provider services where they save real effort, know the exit cost |

## Security and identity

| Question | A strong answer covers |
|---|---|
| What is the difference between authentication and authorisation? | Proving who you are versus deciding what you may do |
| How does single sign-on work at a high level? | A trusted identity provider authenticates the user and issues a signed token that applications accept, so passwords are not shared with each application |
| What does least privilege mean in practice? | Each person and service gets only the access it needs, for only as long as it needs it; reviewed regularly; no shared administrator accounts |
| What does "zero trust" mean? | Do not trust a request because of where it comes from on the network; verify identity and device on every request and limit what each can reach |
| Where do you encrypt data, and who holds the keys? | In transit and at rest as a baseline; key management, rotation and separation of duties are the real questions |
| How do you store and distribute secrets such as passwords and keys? | A dedicated secrets store, never in code or configuration files; access by identity; rotation; audit |
| How do you bring security into a design early? | Identify what is valuable and who might attack it, draw the trust boundaries, involve security at design time, and build checks into the delivery pipeline |
| How do you design a system that serves several customers from one platform? | Decide the level of separation for data, compute and network; consider the noisy neighbour problem, per-customer encryption, and proving the separation to an auditor |

## Reliability and operations

| Question | A strong answer covers |
|---|---|
| What is the difference between high availability and disaster recovery? | Surviving the failure of a component with little or no interruption versus recovering from the loss of a whole site or from data corruption |
| What do you monitor, and how do you avoid too many alerts? | What the user experiences first: errors, latency, throughput and saturation; alert on symptoms that need action, not on every cause |
| What is a circuit breaker? | After repeated failures, stop calling a struggling dependency for a period and fail fast or fall back, so the problem does not spread |
| How do you deploy without downtime? | Run old and new versions side by side and shift traffic, or replace instances gradually; keep database changes backward compatible; be able to roll back |
| What is graceful degradation? Give an example. | Keeping the core function working when a non-essential part fails, such as showing a product page without recommendations |
| How do you know your disaster recovery plan works? | Only by testing it: restore backups, fail over on purpose, time it, and fix what the rehearsal reveals |
| What are service level indicators, objectives and agreements? | The measure, the target for that measure, and the commitment made to a customer with consequences if missed |
| How do you run a review after a major incident? | A timeline of facts, contributing causes not culprits, specific actions with owners, and sharing what was learned |

## Migration and legacy

| Question | A strong answer covers |
|---|---|
| What are the main approaches to moving an application to a new platform? | Move as is, move with small changes, redesign, replace with a product, retire, or leave it; chosen per application by value and risk |
| How do you replace a legacy system gradually? | Put a routing layer in front, build new functions behind it one at a time, move data in step, and retire the old parts as they empty |
| How do you find out what a legacy system really does? | Read the code and the data, observe real traffic and jobs, talk to long-serving users and operators, and distrust the documentation |
| How do you keep data in step while old and new systems run together? | One system owns each piece of data at any time; replicate one way where possible; reconcile regularly; keep the period short |
| How do you decide whether to modernise or replace? | Business value, cost and risk of each, how well a product fits, how much the organisation is willing to change its processes |
| What makes migrations fail? | Undiscovered dependencies, data quality, scope growing mid-flight, no rehearsal, no rollback, and never switching the old system off |

## Governance, cost and ways of working

| Question | A strong answer covers |
|---|---|
| What is an architecture decision record and why keep them? | A short note of one decision, its context, the options and the consequences; saves future teams from guessing or reopening settled questions |
| What makes a good architecture principle? | A short statement with a reason and a consequence, which actually rules something out, and is few enough in number to remember |
| What is the purpose of an architecture review board, and how does it go wrong? | Consistency and risk control across projects; goes wrong when it is late, slow or a gate without advice |
| How do you estimate the running cost of a design? | Identify the main cost drivers (compute hours, storage, data transfer, licences, support), size each from the requirements, give a range and state assumptions |
| How do you reduce the cost of an existing system? | Measure first; right-size, switch off what is idle, commit to steady usage, move cold data to cheaper storage, then consider redesign |
| How do you weigh up a new technology? | The problem it solves, maturity and community, skills, operating cost, exit path, and a small trial before commitment |
| How do you document an architecture for different audiences? | Several views at different levels: context for everyone, components for builders, deployment for operators; plus decisions and risks |
| How do you work with agile delivery teams as an architect? | Enough design up front to set direction and guard the costly decisions, then evolve alongside the team; be present, not a document handed over |
| How do you prioritise non-functional requirements when they conflict? | Tie each to a business consequence and have the accountable person choose; record the choice |
| What is the difference between a solution architect and an enterprise architect? | Shape of one solution versus the direction of the whole organisation's technology and how it serves strategy; the solution architect works within the enterprise architect's guardrails |

## AI in solutions

| Question | A strong answer covers |
|---|---|
| When is a language model the right tool, and when is it not? | Good for drafting, summarising, classifying and searching unstructured text; poor where the answer must be exact, repeatable or provably correct, where ordinary code or a rule does better |
| How do you give a model knowledge of your organisation's documents? | Search for relevant passages at the time of the question and include them in the request (retrieval-augmented generation); compared with further training it stays current, can show sources and respects access rules |
| What is a hallucination and how do you reduce the harm? | A fluent answer that is wrong or unsupported; ground answers in retrieved sources, show the sources, allow "not found", keep a person in the loop where errors are costly |
| How do you test a system whose output varies? | A fixed set of representative inputs with approved answers or scoring criteria, run on every change to model, instructions or data; plus sampling of live output by people who know the subject |
| What is prompt injection and how do you design for it? | Text in a document or message that the model treats as an instruction; assume it will happen, limit what the model can do, separate trusted instructions from untrusted content, require approval for actions |
| What are the data protection questions for a hosted model? | What is sent, where it is processed, whether it is kept or used for training, the contract terms, and whether personal data can be removed first |
| What drives the cost and speed of a model-based feature? | Amount of text in and out per request, model size, request volume; reduce with shorter context, caching, and smaller models for simple cases |
| When would you let a model take actions, not only write text? | When the actions are low-risk or reversible, permissions are narrow, every action is logged, and anything costly needs a person's approval |

## Frameworks you may be asked about

Enterprise panels sometimes ask which frameworks you use. A sentence on each is usually enough, with an example of where it helped.

| Name | What it is | A sensible position |
|---|---|---|
| C4 model | A way of drawing software at four levels: context, containers, components and code | Useful for the first two levels, which are what step 3 and step 4 of the design method produce |
| TOGAF | An enterprise architecture framework from The Open Group, built around a staged method for developing architecture | Know the vocabulary if the employer uses it; say you take what helps and do not apply all of it to every project |
| Well-architected frameworks | Each large cloud provider's review guide, organised under headings such as reliability, security, cost, operations and performance | A good checklist for step 6. Read the one for the platform the employer uses |
| ISO/IEC 25010 | A standard list of software quality characteristics | A source for the quality attributes in Chapter 4 when someone asks where your list comes from |

## Using the bank

Do two or three sections a session, aloud, with a one-minute limit for each question. For any you marked shaky, write a three-line answer and come back to it two days later. For any you marked blank that matter for the role, read one good primary source on the topic, then explain it aloud to an imaginary colleague. Being able to say it is the test. Recognising it on the page is not.
