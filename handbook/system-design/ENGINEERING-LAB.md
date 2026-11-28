# Engineering Lab — Evolution Plan

Concept-first experiments linked to ELI. This is a proposed architecture, not a description of private company systems. See [source catalog](REAL-WORLD-CASES.md) and [fundamentals](FUNDAMENTALS.md); article contents have not been independently reviewed.

## Portfolio
| Inspired by | Lab | Concepts | Candidate code architecture | Evidence |
|---|---|---|---|---|
| Kafka | Durable event inbox/log | Idempotency, ordering, partitions, replay, backpressure | Ports/adapters, modular monolith | Duplicate effects, lag, throughput, recovery |
| WhatsApp / Slack | Messaging | Connections, acknowledgements, offline sync | State machine, adapters | Reconnect, ordering, delivery |
| Google Docs | Collaboration | Concurrency, OT/CRDT | Strategy, domain model | Convergence under reordered operations |
| YouTube / Prime Video / Spotify | Media pipeline | Object storage, async jobs, cache, streaming | Pipes and filters, EDA | Job latency, retries, cache behavior |
| Airbnb | Booking | Isolation, reservations, expiry | Domain model, Clean Architecture | No double booking under contention |
| Uber | Location and ETA | Spatial indexes, routing, synthetic traffic, matching | Strategy, modular monolith | ETA error on synthetic ground truth, matching latency |
| Meta / X / Reddit / Bluesky | Social feed | Graphs, fanout, hot keys, pagination | Vertical slices, optional CQRS | Read/write amplification, freshness |
| Google Search | Search | Indexing, ranking, freshness | Pipeline, adapters | Relevance on labeled dataset, query latency |

## Repository boundaries
Keep independent runnable labs in pocs/<slug>; documentation in handbook/system-design/cases/<slug>; ELI in learning-intelligence. Share experiment result formats before extracting runtime libraries. Avoid mandatory shared infrastructure or premature plugin systems.

## Current event inbox evolution
- V0.1: user-reported seven passing tests and rollback/dedup demonstrations.
- V0.2: HTTP/HMAC, application port, bounded poison-event retries, concurrency tests; local validation not confirmed.
- V0.3: reproducible workloads, latency percentiles, throughput, backlog, resource measurements.
- V0.4: educational partitioned log, offsets, ordering, replay and retention.
- V0.5: backpressure, overload and fault experiments.
- V0.6: compare relational inbox, queue and log under equivalent requirements.
- V1.0: reproducible evidence and ADRs, not production certification.

## Experiment contract
Every experiment records hypothesis, concept IDs, case references, workload and seed, environment, implementation revision, correctness assertions, measured results, limitations and decision. Never mark a concept mastered solely from reading or a passing unit test. Use the shared evaluation rubric.

## Architecture policy
Compare simple layers/MVC, ports and adapters, Clean Architecture, vertical slices, domain models, plugin boundaries and relevant design patterns when a concrete change axis justifies them. Compare modular monolith, EDA and independently deployed services only under explicit constraints. Preserve existing PoC behavior and avoid extracting shared libraries until multiple implementations demonstrate a stable abstraction.

## ELI integration (proposed)
Map concept -> source -> case -> experiment -> evidence -> ADR. Store references and provenance, not copied article bodies. Human review approves evidence and decisions. No automatic infrastructure execution or repository mutation by ELI without approval.

Next gate: validate V0.2 locally, then implement V0.3 benchmark tooling. No new lab runtime or ELI feature is implemented by this document.
