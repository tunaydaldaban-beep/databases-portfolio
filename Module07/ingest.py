import sqlite3, csv, gzip, time
from pathlib import Path
from contextlib import closing

BASE = Path(__file__).resolve().parent
DB = BASE / "shifts.db"
QUERY = (BASE / "queries.sql").read_text(encoding="utf8")
# Carrier codes in the pinned nycflights13 release, independent of leftover DB rows.
CARRIER_CODES = frozenset("9E AA AS B6 DL EV F9 FL HA MQ OO UA US VX WN YV".split())
INSERT = """INSERT INTO departure(source_row,month,origin,carrier,hour,delay)
VALUES (?,?,?,?,?,?) ON CONFLICT(source_row) DO UPDATE SET
month=excluded.month,origin=excluded.origin,carrier=excluded.carrier,
hour=excluded.hour,delay=excluded.delay
WHERE (month,origin,carrier,hour,delay) IS NOT
(excluded.month,excluded.origin,excluded.carrier,excluded.hour,excluded.delay)"""


def parse(i, row):
    month, origin, carrier, hour, delay = row
    return (
        i,
        int(month),
        origin,
        carrier,
        int(hour),
        None if delay == "NA" else int(delay),
    )


def load(db, rows):
    rejected = []
    for i, row in enumerate(rows, 1):
        try:
            db.execute(INSERT, parse(i, row))
        except (ValueError, sqlite3.IntegrityError, OverflowError) as e:
            rejected.append((i, str(e)))
    return rejected


def read_airlines(file):
    reader = csv.reader(file, strict=True)
    if next(reader, None) != ["carrier", "name"]:
        raise ValueError("Unexpected airline header")
    rows = list(reader)
    if any(len(row) != 2 or not row[1].strip() for row in rows):
        raise ValueError("Invalid airline row")
    if len(rows) != len(CARRIER_CODES) or {row[0] for row in rows} != CARRIER_CODES:
        raise ValueError("Expected one row for each of the 16 airline codes")
    return rows


def build(*, require_unchanged=False):
    start = time.perf_counter()
    with closing(sqlite3.connect(DB)) as db:
        db.executescript((BASE / "schema.sql").read_text(encoding="utf8"))
        with (
            db,
            (BASE / "airlines.csv").open(encoding="utf8", newline="") as f,
            gzip.open(
                BASE / "departures.csv.gz", "rt", encoding="utf8", newline=""
            ) as g,
        ):
            carriers = read_airlines(f)
            db.executemany(
                "INSERT INTO airline VALUES(?,?) ON CONFLICT(code) DO UPDATE SET name=excluded.name WHERE name<>excluded.name",
                carriers,
            )
            if db.execute("SELECT COUNT(*) FROM airline").fetchone()[0] != len(
                carriers
            ):
                raise ValueError("Existing database contains unexpected carriers")
            rows = csv.reader(g, strict=True)
            if next(rows, None) != ["month", "origin", "carrier", "hour", "dep_delay"]:
                raise ValueError("Unexpected CSV header")
            errors = load(db, rows)
            if errors:
                raise ValueError(
                    f"Rejected {len(errors)} rows {errors[:3]}. Previous snapshot retained."
                )
            summary = db.execute(
                "select count(*),count(delay),sum(late) from departure"
            ).fetchone()
            if summary[0] != 336776 or rows.line_num != 336777:
                raise ValueError("Incomplete snapshot")
            if require_unchanged and db.total_changes:
                raise AssertionError(f"Replay changed {db.total_changes} rows")
            print(
                "scheduled, observed, late",
                summary,
                "changes",
                db.total_changes,
                "ms",
                round(1000 * (time.perf_counter() - start)),
            )
    return summary


if __name__ == "__main__":
    build()
