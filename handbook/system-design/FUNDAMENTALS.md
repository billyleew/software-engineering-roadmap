# System Design Fundamentals — Concepts Before Tools

Source: user-provided screenshot of “30 Blogs to Learn 30 Must-Know System Design Concepts” and [shared link](https://lnkd.in/p/dWU4_A-4). The 30 topic names and shortened links below are transcribed from the screenshot; destinations and article claims have not been independently verified. Learning objectives and experiments are our own proposed additions, not article summaries.

## Learning contract

Read → Understand → Challenge → Design → Implement → Test → Measure → Decide.

For each concept record definition, problem, mechanism, invariants, assumptions, failure modes, alternatives, trade-offs, experiment, evidence, and adoption/revisit criteria. Learn concepts independently of vendors. Use tools only as experimental implementations. Do not reinvent production infrastructure merely to avoid a tool.

## Source curriculum (original order)

| ID | Concept and candidate reading | Learning focus | Practical experiment |
|---|---|---|---|
| SD-01 | [Client-server](https://lnkd.in/g_qgDy5r) | Responsibilities and request lifecycle | Trace request from client to server |
| SD-02 | [IP address](https://lnkd.in/gwgbhB4g) | Addressing, routing, private/public networks | Inspect local routes and sockets |
| SD-03 | [DNS](https://lnkd.in/gDSvyTfd) | Resolution, TTL, caching | Compare cold and cached lookups |
| SD-04 | [HTTP / HTTPS](https://lnkd.in/gAedcVAu) | Methods, status, headers, TLS trust | Inspect requests and certificate validation |
| SD-05 | [Latency](https://lnkd.in/ghaz-Dbj) | End-to-end delay and tail latency | Measure p50/p95/p99 |
| SD-06 | [APIs](https://lnkd.in/g7WcA3yS) | Contracts, compatibility and errors | Write contract tests |
| SD-07 | [REST API](https://lnkd.in/gZPmMP4q) | Resource semantics and statelessness | Implement resource endpoint |
| SD-08 | [GraphQL](https://lnkd.in/gNZtJ-uv) | Typed query schema and execution cost | Compare query shapes and N+1 |
| SD-09 | [WebSockets](https://lnkd.in/dJ7f287B) | Persistent bidirectional communication | Test disconnect and reconnect |
| SD-10 | [Webhooks](https://lnkd.in/gt-6Gjus) | Push delivery, authentication, retries | Extend event inbox |
| SD-11 | [Databases](https://lnkd.in/dR56cwrB) | Persistence, transactions and access patterns | Test rollback and isolation |
| SD-12 | [SQL vs NoSQL](https://lnkd.in/gjnDPR2e) | Relational constraints vs alternative data models | Compare access patterns and invariants |
| SD-13 | [Indexing](https://lnkd.in/gunMNQZu) | Read/write/storage trade-offs | Compare query plans before/after index |
| SD-14 | [Denormalization](https://lnkd.in/g74hqeEC) | Redundant data and consistency | Compare join vs projection |
| SD-15 | [Blob storage](https://lnkd.in/gfsz2_ZX) | Object identity, metadata and durability | Implement upload/checksum workflow |
| SD-16 | [Vertical scaling](https://lnkd.in/gSB6hxeX) | Resource limits of one instance | Vary CPU/memory limits |
| SD-17 | [Horizontal scaling](https://lnkd.in/g5J8gY6n) | Parallel instances and shared state | Compare one vs multiple workers |
| SD-18 | [Load balancer](https://lnkd.in/gTj98NUn) | Traffic distribution and health | Compare distribution policies |
| SD-19 | [Reverse proxy](https://lnkd.in/db95eMd2) | Intermediary routing and trust boundaries | Trace forwarded requests |
| SD-20 | [CDN](https://lnkd.in/gkduKz2D) | Edge delivery, cache keys and freshness | Model origin vs edge latency |
| SD-21 | [Caching](https://lnkd.in/gttrVmyc) | Locality, invalidation and staleness | Measure hit rate and stale reads |
| SD-22 | [Replication](https://lnkd.in/gTrWWkn5) | Copies, lag and failover | Simulate lag and stale reads |
| SD-23 | [Sharding](https://lnkd.in/gMm8hBKB) | Distribution across independent data nodes | Test skew and hot keys |
| SD-24 | [Partitioning](https://lnkd.in/gFaewM6x) | Logical/physical subdivision and routing | Compare partition pruning and key distribution |
| SD-25 | [CAP theorem](https://lnkd.in/g56RJzDN) | Consistency/availability trade-off during network partition | Simulate partition and record behavior |
| SD-26 | [Microservices](https://lnkd.in/gTKTMyHz) | Independent deployment and ownership boundaries | Compare module vs service extraction |
| SD-27 | [API gateway](https://lnkd.in/gtyXmvf4) | Cross-cutting routing and policy | Test routing and authentication boundary |
| SD-28 | [Message queue](https://lnkd.in/gFHKHpMD) | Asynchrony, acknowledgement and redelivery | Test durable inbox and retry |
| SD-29 | [Rate limiting](https://lnkd.in/gMysGEXS) | Admission control and fairness | Compare token bucket and sliding window |
| SD-30 | [Idempotency](https://lnkd.in/gkhCtCRj) | Repeated operation and stable effects | Test duplicate and concurrent delivery |

## Additional concepts proposed by our roadmap (not from the screenshot)

Concurrency and synchronization; isolation and consistency models; consensus and leader election; durability and write-ahead logging; backpressure and flow control; timeouts, retries, jitter and circuit breakers; delivery semantics and ordering; transactional outbox and inbox; observability and SLOs; security and threat modeling; capacity planning and cost; schema evolution and compatibility.

## Evidence progression

Discovered → understood → implemented → tested → measured → reviewed. Status is per concept and requires evidence links; reading alone does not imply mastery. A concept can appear in multiple cases and a case can exercise multiple concepts. ELI integration is proposed, not implemented.

## Current case mapping

The Kafka-inspired durable inbox PoC is a practical vehicle for SD-05 latency, SD-06 APIs, SD-10 webhooks, SD-11 databases, SD-13 indexing, SD-14 denormalization, SD-17 horizontal scaling, SD-28 message queues and SD-30 idempotency. These are learning targets, not claims of completed mastery or Kafka equivalence. V0.1 local tests passed for deduplication and transactional rollback; V0.2 HTTP and concurrency validation and V0.3 performance evidence remain pending in the available record.

Use the [case template](CASE-TEMPLATE.md), [architecture-to-code framework](ARCHITECTURE-TO-CODE.md), and [evaluation rubric](CASE-EVALUATION-RUBRIC.md).
