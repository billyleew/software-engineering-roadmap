import sqlite3
import pytest
from eli.study import LESSONS, today, complete, progress
from eli.event_curriculum import DETAILS
from eli.study_web import lesson_visual
from eli.event_lab import Event, MemoryLog, Projection


def test_curriculum():
    slugs = [row[0] for row in LESSONS]
    assert len(slugs) == len(set(slugs))
    assert len(DETAILS) == 10
    with sqlite3.connect(":memory:") as db:
        for slug in slugs[:7]:
            complete(db, slug)
        assert today(db, "2026-12-08")["slug"] == "async-messaging"
        complete(db, "async-messaging")
        assert today(db, "2026-12-08")["slug"] == "async-messaging"
        assert today(db, "2026-12-09")["slug"] == "pubsub"
        assert sum(row["completed"] for row in progress(db)) == 8


def test_visuals():
    for slug in DETAILS:
        assert "<details>" in lesson_visual(slug)
        assert 'class="flow"' in lesson_visual(slug)
    assert lesson_visual("idempotency") == ""


def test_fanout_failure_and_replay():
    log = MemoryLog()
    for event in (Event("a", 100), Event("b", 250), Event("a", 100)):
        log.append(event)
    first, second = Projection(log), Projection(log)
    first.drain()
    with pytest.raises(RuntimeError, match="injected"):
        second.step(fail=True)
    assert second.offset == second.total == 0
    assert second.seen == set()
    second.drain()
    rebuilt = Projection(log)
    rebuilt.drain()
    assert first.total == second.total == rebuilt.total == 350
    assert first.offset == second.offset == rebuilt.offset == 3
