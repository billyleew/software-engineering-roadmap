"""Original event-driven curriculum; references are reading candidates."""

TRACK = [
  [
    "async-messaging",
    "Asynchronous messaging",
    "Decouple acceptance from execution; buffering absorbs bursts but not sustained overload.",
    "Compare synchronous work with a bounded queue; measure backlog and latency.",
    "https://www.enterpriseintegrationpatterns.com/",
    "Producer|Bounded queue|Worker",
    "Does a queue eliminate sustained overload?",
    "No. Admission or capacity must change."
  ],
  [
    "pubsub",
    "Publish-subscribe fan-out",
    "Independent subscriptions maintain independent progress; competing workers share work.",
    "Run the event log lab and compare two subscriber checkpoints.",
    "https://kafka.apache.org/documentation/",
    "Publisher|Event log|Subscriber groups",
    "Should independent subscribers share a checkpoint?",
    "No. Each needs its own progress."
  ],
  [
    "activity-tracking",
    "Activity tracking",
    "Capture behavioral events with stable identifiers and event timestamps; minimize personal data.",
    "Generate synthetic clicks and count distinct users per window.",
    "https://kafka.apache.org/documentation/",
    "Client|Collector|Analytics",
    "Can arrival time differ from event time?",
    "Yes; network delays and retries reorder arrivals."
  ],
  [
    "log-aggregation",
    "Log aggregation",
    "Structured logs and correlation identifiers connect observations across components.",
    "Emit JSON logs from three simulated services and group by trace ID.",
    "https://opentelemetry.io/",
    "Services|Collector|Log store",
    "Does a correlation ID guarantee causal ordering?",
    "No; it links observations, not their order."
  ],
  [
    "stream-processing",
    "Stream processing",
    "Stateful transformations use windows and explicit late-event policies.",
    "Aggregate synthetic timestamps into minute windows and inject late events.",
    "https://flink.apache.org/",
    "Raw stream|Window processor|Results",
    "Why distinguish event time from processing time?",
    "Late arrivals otherwise distort time-based results."
  ],
  [
    "metrics-alerting",
    "Metrics and alerting",
    "Measure rates, saturation and latency; alerts should reflect actionable symptoms.",
    "Generate backlog measurements and compare threshold versus sustained alerts.",
    "https://prometheus.io/docs/",
    "Telemetry|Aggregator|Alert",
    "Is every CPU spike an incident?",
    "No; duration, symptoms and context matter."
  ],
  [
    "event-sourcing",
    "Event sourcing",
    "Authoritative domain events reconstruct state; a broker alone does not establish event sourcing.",
    "Replay deposits and withdrawals and compare reconstructed balances.",
    "https://martinfowler.com/eaaDev/EventSourcing.html",
    "Command|Event store|Projection",
    "Does publishing events imply event sourcing?",
    "No; the event history must be authoritative."
  ],
  [
    "cdc",
    "Change Data Capture",
    "Capture committed database changes from a change log; handle duplicates and schema evolution.",
    "Model committed and rolled-back changes; verify only committed changes reach a projection.",
    "https://debezium.io/documentation/",
    "Database|Change log|Read model",
    "Is CDC identical to transactional outbox?",
    "No; CDC is a capture mechanism, outbox records explicit messages atomically."
  ],
  [
    "data-pipelines",
    "Data pipelines",
    "Separate ingestion, transformation and analytical storage; define schema and replay contracts.",
    "Transform synthetic inbox events into partitioned datasets; compare query scans.",
    "https://aws.amazon.com/architecture/",
    "Sources|Transform|Data lake",
    "Does partitioning always improve queries?",
    "No; excessive small partitions can increase overhead."
  ],
  [
    "replay-recovery",
    "Replay and recovery",
    "Retained history and durable checkpoints enable rebuilding; side effects need idempotency.",
    "Run the event log lab, inject failure and rebuild a projection.",
    "https://kafka.apache.org/documentation/",
    "History|Checkpoint|Projection",
    "When should progress advance?",
    "After successful processing, coordinated with effects where possible."
  ]
]

LESSONS = tuple(tuple(row[:5]) for row in TRACK)
DETAILS = {row[0]: (row[5].split('|'), row[6], row[7]) for row in TRACK}
