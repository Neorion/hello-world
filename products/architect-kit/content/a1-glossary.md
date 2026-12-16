# Glossary

Plain definitions of terms used in this guide and commonly heard in architect interviews.
{: .lede }

| Term | Meaning |
|---|---|
| API | A defined way for one piece of software to request something from another |
| API gateway | A single entry point in front of a set of APIs that handles common concerns such as authentication and rate limiting |
| Asynchronous | The sender does not wait for the receiver to finish; the work is completed later |
| Availability zone | One of several physically separate sites within a cloud region, each made up of one or more data centres |
| Batch | Processing data in scheduled groups, not as each item arrives |
| Cache | A fast temporary copy of data kept to avoid repeating slow work |
| Circuit breaker | A safeguard that stops calls to a failing dependency for a time so the failure does not spread |
| Compensating action | A step that undoes the effect of an earlier step when a multi-step process fails part-way |
| Container | A lightweight package holding an application and what it needs to run, isolated from others on the same machine |
| Decision record | A short document capturing one architecture decision, its context, options and consequences |
| Eventual consistency | Copies of data may briefly differ and will agree after a short delay |
| Failover | Switching to a standby when the active component fails |
| Idempotent | Safe to repeat: doing it twice has the same effect as doing it once |
| Identity provider | The trusted service that authenticates users and issues tokens that applications accept |
| Infrastructure as code | Defining servers, networks and services in version-controlled files that tools apply automatically |
| Latency | The delay between a request and its response |
| Load balancer | A component that spreads requests across several instances and avoids unhealthy ones |
| Managed service | A service the provider operates for you, including patching, backup and scaling |
| Message queue | A store that holds messages until a consumer is ready to process them, each message going to one consumer |
| Microservices | An application built as a set of small services that are deployed and scaled independently |
| Non-functional requirement | A requirement about how well a system performs, such as availability, speed or security; also called a quality attribute |
| Partitioning (sharding) | Splitting data across several machines according to a key |
| Publish-subscribe | A messaging style where every subscriber to a topic receives each message |
| Region | A geographic area in which a cloud provider operates data centres |
| Replication | Keeping copies of data on more than one machine or site |
| RPO | Recovery point objective: how much recent data, measured in time, may be lost in a disaster |
| RTO | Recovery time objective: how long the system may be unavailable after a disaster |
| Serverless | Running code without managing servers, usually paying only when it runs |
| Single point of failure | A component whose failure stops the whole system |
| SLA, SLO, SLI | A service level agreement is a commitment to a customer; an objective is an internal target; an indicator is the measurement used |
| Stateless | Holding no client-specific data between requests, so any instance can serve any request |
| Synchronous | The caller waits for the response before continuing |
| System of record | The system that holds the authoritative version of a piece of data |
| Throughput | The amount of work a system completes in a given time |
| Trust boundary | A line in a design where the level of trust changes, such as between the internet and an internal network |
