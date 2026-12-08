"""Original, concept-first starter curriculum and persistent daily assignments."""
from datetime import date
from zoneinfo import ZoneInfo
from datetime import datetime

LESSONS = (
 ("idempotency", "Idempotency", "Repeated delivery must not repeat the intended effect. A unique key and atomic transaction protect our local projection; external side effects require separate guarantees.", "Submit the same delivery ID twice in the event inbox. Verify the projection increases once.", "https://github.com/billyleew/software-engineering-roadmap/tree/feat/platform-engineering-sre-handbook/pocs/kafka-event-inbox"),
 ("transactions", "Transactions and atomicity", "Atomicity groups writes into an all-or-nothing unit. Isolation and durability are separate guarantees.", "Inject a failure before commit; compare the projection before and after retry.", "https://www.postgresql.org/docs/current/tutorial-transactions.html"),
 ("latency", "Latency and throughput", "Latency measures time per operation; throughput measures completed operations per unit time. Tail latency can expose contention hidden by averages.", "Time 100 local submissions and record throughput and latency percentiles; document your environment.", "https://algomaster.io/"),
 ("ordering", "Ordering and partitioning", "Partitioning divides data or work by a key. Per-partition ordering is not global ordering.", "Group synthetic events by entity and explain what breaks when two workers reorder them.", "https://newsletter.systemdesign.one/p/how-kafka-works"),
 ("backpressure", "Backpressure", "When producers exceed consumer capacity, bounded admission or flow control prevents unbounded resource growth.", "Draw an arrival-versus-service-rate model and predict backlog growth.", "https://designed-to-scale.vercel.app/"),
 ("retries", "Retries and failure handling", "Retries improve recovery from transient failures but amplify load. Bound attempts, distinguish permanent failures, and make effects idempotent.", "Run the V0.2 poison-event test and explain why a permanent error should not be retried indefinitely.", "https://github.com/billyleew/software-engineering-roadmap/blob/feat/platform-engineering-sre-handbook/pocs/kafka-event-inbox/V0.2.md"),
 ("architecture", "Ports and adapters", "Application policy depends on contracts rather than concrete transport or persistence. Introduce abstractions where substitution or testing benefits justify them.", "Compare the fake repository test with the PostgreSQL integration test. Explain what each proves.", "https://github.com/billyleew/software-engineering-roadmap/blob/feat/platform-engineering-sre-handbook/handbook/system-design/ARCHITECTURE-TO-CODE.md"),
)
from .event_curriculum import LESSONS as EVENT_LESSONS

LESSONS += EVENT_LESSONS

def initialize(db):
    db.executescript("""CREATE TABLE IF NOT EXISTS study_progress(
      slug TEXT PRIMARY KEY, completed_at TEXT NOT NULL);
      CREATE TABLE IF NOT EXISTS daily_study(
      day TEXT PRIMARY KEY, slug TEXT NOT NULL);""")

def today(db, day=None):
    initialize(db)
    day = day or datetime.now(ZoneInfo("America/Sao_Paulo")).date().isoformat()
    date.fromisoformat(day)
    db.execute("BEGIN IMMEDIATE")
    try:
        row = db.execute("SELECT slug FROM daily_study WHERE day=?", (day,)).fetchone()
        if row:
            slug = row[0]
        else:
            done = {r[0] for r in db.execute("SELECT slug FROM study_progress")}
            slug = next((x[0] for x in LESSONS if x[0] not in done), LESSONS[0][0])
            db.execute("INSERT INTO daily_study VALUES(?,?)", (day, slug))
        db.commit()
    except Exception:
        db.rollback()
        raise
    lesson = next(x for x in LESSONS if x[0] == slug)
    return dict(zip(("slug","title","concept","exercise","reference"),lesson), day=day)

def complete(db, slug):
    initialize(db)
    if slug not in {x[0] for x in LESSONS}:
        raise ValueError("Unknown lesson")
    db.execute("INSERT OR IGNORE INTO study_progress VALUES(?,?)",
               (slug, datetime.now(ZoneInfo("America/Sao_Paulo")).isoformat()))
    db.commit()

def progress(db):
    initialize(db)
    done = {r[0] for r in db.execute("SELECT slug FROM study_progress")}
    return [{"slug": x[0], "title": x[1], "completed": x[0] in done} for x in LESSONS]
