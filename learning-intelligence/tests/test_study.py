import sqlite3
from eli.study import today, complete, progress

def test_daily_assignment_and_progress():
    db = sqlite3.connect(":memory:")
    first = today(db, "2026-12-01")
    assert first["slug"] == "idempotency"
    complete(db, first["slug"])
    assert today(db, "2026-12-01") == first
    assert today(db, "2026-12-02")["slug"] == "transactions"
    assert progress(db)[0]["completed"]
