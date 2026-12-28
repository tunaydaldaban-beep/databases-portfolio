from ingest import BASE, DB, QUERY, build, load
import sqlite3, statistics, time, csv, gzip
from collections import defaultdict

first = build()
second = build()
assert first == second == (336776, 328521, 72914)
src = sqlite3.connect(DB)
d = sqlite3.connect(":memory:")
src.backup(d)
src.close()
d.execute("pragma foreign_keys=on")
assert not d.execute("pragma foreign_key_check").fetchall()
print("SQLite", sqlite3.sqlite_version, "bytes", DB.stat().st_size)
params = ("EWR", 7, 100)
d.execute("drop index ix_shift")
for stage in ("before", "after"):
    if stage == "after":
        d.execute("create index ix_shift on departure(origin,month,hour,late)")
    print(stage, list(d.execute("EXPLAIN QUERY PLAN " + QUERY, params)))
    result = d.execute(QUERY, params).fetchall()
    if stage == "before":
        expected = result
    assert result == expected
    samples = []
    for _ in range(9):
        start = time.perf_counter()
        d.execute(QUERY, params).fetchall()
        samples.append(round(1000 * (time.perf_counter() - start), 3))
    print("median ms", statistics.median(samples), samples)
    print("top hour", result[0])
# Recount directly from the published source projection.
counts = defaultdict(lambda: [0, 0, 0])
with gzip.open(BASE / "departures.csv.gz", "rt") as f:
    for r in csv.DictReader(f):
        c = counts[r["origin"], int(r["month"]), int(r["hour"])]
        c[0] += 1
        if r["dep_delay"] != "NA":
            c[1] += 1
            c[2] += int(r["dep_delay"]) >= 15
for origin in ("EWR", "JFK", "LGA"):
    for month in range(1, 13):
        rows = d.execute(QUERY, (origin, month, 1)).fetchall()
        assert len(rows) == sum(
            v[1] > 0 for (o, m, h), v in counts.items() if (o, m) == (origin, month)
        )
        for h, n, k, u, l, p in rows:
            assert (
                [n, k, l] == counts[origin, month, h]
                and u == n - k
                and abs(p - 100 * l / k) < 0.051
            )
print("36 airport-month comparisons passed")
assert not d.execute(QUERY, ("XXX", 7, 100)).fetchall()
# Deliberately unsafe syntax test on an isolated toy table, fixed literal only.
toy = sqlite3.connect(":memory:")
toy.executescript("CREATE TABLE label(name TEXT); INSERT INTO label VALUES('A'),('B');")
value = "x' OR '1'='1"
print(
    "toy naive",
    toy.execute("SELECT name FROM label WHERE name='" + value + "'").fetchall(),
    "bound",
    toy.execute("SELECT name FROM label WHERE name=?", (value,)).fetchall(),
)
d.execute("delete from departure")
bad = load(
    d,
    [["7", "EWR", "UA", "16", s] for s in ("14", "15", "NA", "abc")]
    + [["7", "EWR", "XX", "9", "1"], ["7", "EWR", "UA", "24", "1"], []],
)
print("rejected", bad)
assert len(bad) == 4 and d.execute(
    "select late from departure order by source_row"
).fetchall() == [(0,), (1,), (None,)]
assert d.execute(QUERY, ("EWR", 7, 1)).fetchone() == (16, 3, 2, 1, 1, 50.0)
print("boundary, null denominator, missing field, FK and hour checks passed")
