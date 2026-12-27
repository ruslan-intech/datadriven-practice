import json
from datetime import datetime, timezone

KINDS = {1: "INTERNAL", 2: "SERVER", 3: "CLIENT", 4: "PRODUCER", 5: "CONSUMER"}
FIELDS = ("span_id", "trace_id", "service", "kind",
          "started_at", "duration_ms", "error")


def clean(rec):
    start = int(rec["start_time"])
    end = int(rec["end_time"])
    started = datetime.fromtimestamp(start // 1_000_000_000, timezone.utc)
    return (
        rec["span_id"],
        rec["trace_id"],
        rec["service"],
        KINDS[rec["kind"]],
        started.strftime("%Y-%m-%dT%H:%M:%SZ"),
        (end - start) / 1_000_000,
        rec["status_code"] == 2,
    )


class Handler:
    def __init__(self):
        self.held = {}

    def process(self, raw):
        try:
            row = clean(json.loads(raw))
            old = self.held.get(row[0])
            if old and old[3] == "SERVER" and row[3] != "SERVER":
                return []
            self.held[row[0]] = row
        except (ValueError, KeyError, TypeError):
            pass
        return []

    def finalize(self):
        for row in self.held.values():
            yield dict(zip(FIELDS, row))
