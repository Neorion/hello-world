# Quality attributes and the numbers behind them

Functional requirements say what a system does. Quality attributes say how well it has to do it, and they are what shape the architecture. Two systems with identical features and different availability targets are different designs.
{: .lede }

You may hear these called non-functional requirements, NFRs, or "the -ilities". The label does not matter. What matters is that you ask about them early and turn vague words into numbers.

## The attributes that drive most designs

| Attribute | The question to ask | What it changes in the design |
|---|---|---|
| Availability | What does an hour of downtime cost? Are there hours when nobody uses it? | Redundancy, number of zones or regions, failover approach, deployment method |
| Recoverability | After a disaster, how soon must it be back, and how much data can be lost? | Backup frequency, replication, standby environments |
| Performance | Who is waiting for a response, and how long is acceptable? | Caching, synchronous or asynchronous flows, data placement |
| Scalability | How big is it on day one, in three years, and at the worst moment of the year? | Stateless services, partitioning, queueing, autoscaling |
| Security | How sensitive is the data, who should reach it, and what rules apply? | Identity, network boundaries, encryption, audit, tenancy |
| Consistency | Is it acceptable for two users to briefly see different answers? | Choice of data store, transactions, event-driven or direct updates |
| Operability | Who runs this, and how will they know it is unhealthy? | Monitoring, logging, runbooks, automation, managed services |
| Changeability | What is most likely to change, and how often will it be released? | Modularity, interfaces, deployment pipeline, feature flags |
| Cost | What is the budget to build and to run? Who pays for growth? | Almost everything: each line above has a price |
| Compliance | Which laws, standards or internal policies apply? | Data location, retention, segregation, evidence for audit |

!!! tip "Turning a vague answer into a requirement"
    "It needs to be highly available" is not a requirement. Follow up with: "If it went down at two in the afternoon on a weekday, how long before someone senior gets a phone call?" The answer to that is the real requirement.

## Availability in hours and minutes

Availability targets are usually quoted in "nines". Learn what they mean in hours and minutes, because the difference between them is the difference between architectures.

| Target | Downtime allowed per year | Downtime allowed per 30 days | What it usually takes |
|---|---|---|---|
| 99% | 3.65 days | 7.2 hours | A single well-run instance with backups |
| 99.5% | 1.8 days | 3.6 hours | As above, with quick restore |
| 99.9% | 8.8 hours | 43 minutes | Redundant instances, automated failover within one site or region |
| 99.95% | 4.4 hours | 22 minutes | Multiple zones, no manual steps in recovery |
| 99.99% | 53 minutes | 4.3 minutes | Multiple zones throughout, zero-downtime deployment, possibly multiple regions |
| 99.999% | 5.3 minutes | 26 seconds | Multiple regions, everything automated, very high cost |

Each extra nine costs considerably more than the last, in money and in complexity. A good architect asks whether the business case supports it.

### Availability adds up, or rather multiplies

If a request has to pass through several components and all of them must work, multiply their availabilities.

!!! example "Three components in a chain"
    A web tier, an application tier and a database, each available 99.9% of the time, and all three needed for a request to succeed:

    0.999 × 0.999 × 0.999 = 0.997, or 99.7%.

    That is about 26 hours of downtime a year, three times what any single component suffers. This is why long chains of synchronous calls are fragile.

Redundancy works the other way. If either of two independent instances can serve the request, the combination fails only when both fail.

!!! example "Two instances side by side"
    Two instances, each available 99% of the time, either one sufficient:

    1 − (0.01 × 0.01) = 0.9999, or 99.99%.

    The catch is the word *independent*. Two instances in the same rack, on the same power feed, running the same faulty release, do not fail independently. In an interview, say that out loud.

## Recovery: RTO and RPO

Two numbers define what recovery means.

- **Recovery time objective (RTO):** how long the business can be without the system after a disaster.
- **Recovery point objective (RPO):** how much recent data the business can afford to lose, measured in time.

| RTO and RPO | Typical approach | Relative cost |
|---|---|---|
| Days, and up to a day of data | Backups restored onto newly built infrastructure | Lowest |
| Hours, and minutes to hours of data | A minimal copy kept running elsewhere, scaled up when needed | Moderate |
| Minutes, and seconds to minutes of data | A full standby environment with data replicated continuously | High |
| Near zero for both | Active in more than one location at once | Highest, and the application must be designed for it |

A common interview trap is a scenario that asks for a near-zero RPO across regions and low write latency at the same time. Synchronous replication across long distances slows every write. Point out the tension and ask which matters more.

## Estimating load quickly

You will often need a rough number in your head. These are the only ones worth memorising.

| Fact | Value |
|---|---|
| Seconds in a day | 86,400 (round to 100,000 for quick sums) |
| One million events a day | About 12 per second on average |
| One billion events a day | About 12,000 per second on average |
| Hours in a year | 8,760 |
| A thousand, a million, a billion bytes | Kilobyte, megabyte, gigabyte (then terabyte, petabyte) |

Average rates hide peaks. Unless you are told otherwise, assume the busiest period is several times the average and say what multiple you have chosen.

!!! example "A sixty-second estimate"
    *Five million sensor readings a day, about 1 kilobyte each, kept for three years.*

    Rate: 5,000,000 ÷ 86,400 is about 58 a second on average. Assume the peak is five times that and call it 300 a second.

    Storage: 5 million × 1 KB is 5 GB a day. Over a year that is about 1.8 TB, and over three years about 5.5 TB before compression or replication.

    Conclusion: the write rate is modest and a single well-sized database could take it. Five or six terabytes also fits in one database, so moving older data to cheaper storage is a way to save money later, not something the design depends on. The interviewer wants that conclusion. The arithmetic is only how you reach it.

## Speed: rough orders of magnitude

Exact figures vary with hardware and network. The orders of magnitude are what matter, because they tell you where time goes.

| Operation | Rough time |
|---|---|
| Reading from memory | Well under a microsecond |
| Reading from a solid-state disk | Tens to hundreds of microseconds |
| A call to another service in the same data centre | Around a millisecond, plus the work it does |
| A simple indexed database query | A few milliseconds |
| A call between continents | A hundred milliseconds or more |
| What a person notices as a delay | Around a tenth of a second and up |

Two lessons follow. Delays add up along a chain: ten calls, each doing a few milliseconds of work, is tens of milliseconds, and the occasional slow call or failure in any one of them is felt by the whole chain. And distance costs time that no amount of hardware removes, which is why data is placed near its users.

## A short list for the interview

You will not have time to ask about all ten attributes. In order, ask about:

1. Scale and peak.
2. Availability, phrased as the cost of downtime.
3. Who is waiting for a response.
4. Data sensitivity and location.
5. Fixed constraints: deadline, budget, mandated technology.

Mention the rest as assumptions when you reach step 6 of the method. The full checklist is in the kit as a separate template for when you have more than five minutes.
