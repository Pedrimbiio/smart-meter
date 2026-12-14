"""Simulated electricity meter with SQLite storage."""
import random
import sqlite3
from datetime import datetime, timezone


def simulate_reading(interval_s=60, rng=random):
    """Return (volts, amps, kwh) for one interval, assuming unity power factor."""
    volts = rng.uniform(225, 245)
    amps = rng.uniform(0.2, 12.0)
    return volts, amps, volts * amps * interval_s / 3_600_000


class Store:
    def __init__(self, path="readings.db"):
        self.db = sqlite3.connect(path)
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS readings"
            "(ts TEXT, volts REAL, amps REAL, kwh REAL)"
        )

    def add(self, volts, amps, kwh):
        with self.db:
            self.db.execute(
                "INSERT INTO readings VALUES (?, ?, ?, ?)",
                (datetime.now(timezone.utc).isoformat(), volts, amps, kwh),
            )

    def total_kwh(self):
        return self.db.execute(
            "SELECT COALESCE(SUM(kwh), 0) FROM readings"
        ).fetchone()[0]
