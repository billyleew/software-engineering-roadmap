"""Single-process event log: fan-out, explicit checkpoints and replay."""
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Event:
    event_id: str
    amount: int


class EventLog(Protocol):
    def append(self, event: Event) -> None: ...
    def read_from(self, offset: int) -> list[Event]: ...


class MemoryLog:
    def __init__(self):
        self.events: list[Event] = []

    def append(self, event: Event) -> None:
        self.events.append(event)

    def read_from(self, offset: int) -> list[Event]:
        return self.events[offset:]


class Projection:
    """In-memory atomicity model, not a durable transaction."""
    def __init__(self, log: EventLog):
        self.log = log
        self.offset = 0
        self.total = 0
        self.seen: set[str] = set()

    def step(self, fail=False):
        events = self.log.read_from(self.offset)
        if not events:
            return False
        event = events[0]
        total = self.total + (0 if event.event_id in self.seen else event.amount)
        seen = self.seen | {event.event_id}
        if fail:
            raise RuntimeError("injected before checkpoint")
        self.total, self.seen, self.offset = total, seen, self.offset + 1
        return True

    def drain(self):
        while self.step():
            pass


def main():
    log = MemoryLog()
    for event in (Event("a", 100), Event("b", 250), Event("a", 100)):
        log.append(event)
    billing, analytics = Projection(log), Projection(log)
    billing.drain()
    try:
        analytics.step(fail=True)
    except RuntimeError:
        assert analytics.offset == analytics.total == 0
    analytics.drain()
    rebuilt = Projection(log)
    rebuilt.drain()
    assert billing.total == analytics.total == rebuilt.total == 350
    print("Independent projections and replay:", rebuilt.total)


if __name__ == "__main__":
    main()
