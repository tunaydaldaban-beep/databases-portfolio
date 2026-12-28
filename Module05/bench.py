from pathlib import Path
import sqlite3, time, statistics, duckdb, os

os.chdir(Path(__file__).parent)


def sql(name):
    return Path(name + ".sql").read_text(encoding="utf8")


def elapsed(fn):
    t = time.perf_counter()
    result = fn()
    return round((time.perf_counter() - t) * 1000, 3), result


def race(db, name):
    a, b = [q for q in sql(name).split(";") if q.strip()]
    expected = sorted(db.execute(a).fetchall())
    assert expected and expected == sorted(db.execute(b).fetchall())
    print(name, len(expected), "matching groups")
    for q in (a, b):
        print(*db.execute("EXPLAIN QUERY PLAN " + q), sep="\n")
    samples = [[], []]
    for i in range(5):
        for j in (i % 2, 1 - i % 2):
            samples[j].append(elapsed(lambda: db.execute((a, b)[j]).fetchall())[0])
    for label, ts in zip(("3NF", "report"), samples):
        print(label, "ms", ts, "median", statistics.median(ts))
    return b, expected


d = sqlite3.connect(":memory:")
d.executescript(sql("small"))
d.execute("UPDATE flat5 SET part_price=9 WHERE job_id=1 AND part_no='P-0001'")
print(
    "conflicting prices",
    d.execute(
        "SELECT DISTINCT part_price FROM flat5 WHERE part_no='P-0001'"
    ).fetchall(),
)
d.execute("DELETE FROM flat5 WHERE job_id=2")
print(
    "cnc-02 remaining",
    d.execute("select count(*) from flat5 where machine_id='cnc-02'").fetchone(),
)
d.execute("INSERT INTO flat5(machine_id,site) VALUES('cnc-99','Berlin')")
print(
    "incomplete insert",
    d.execute("select * from flat5 where job_id is null").fetchone(),
)
Path("normalize.db").unlink(missing_ok=True)
d = sqlite3.connect("normalize.db")
d.executescript(sql("setup"))
assert not d.execute("pragma foreign_key_check").fetchall()
for table, n in [
    ("machine", 50),
    ("part", 10),
    ("job", 20000),
    ("job_part", 200000),
    ("flat_jobpart", 200000),
    ("report_jobpart", 200000),
]:
    count = d.execute("SELECT count(*) FROM " + table).fetchone()[0]
    print(table, count)
    assert n == count
assert not d.execute(
    "select job_id,machine_id,site,technician,part_no,cast(part_price as real),done_on from flat_jobpart except select * from report_jobpart"
).fetchone()
q, expected = race(d, "report")
for stmt in (
    chr(10)
    .join(line for line in sql("writes").splitlines() if not line.startswith("--"))
    .split(";")
):
    if stmt.strip():
        try:
            ms, c = elapsed(lambda: d.execute(stmt))
        except sqlite3.OperationalError as exc:
            if "no such table: dbstat" not in str(exc):
                raise
            print(
                "dbstat unavailable on this SQLite build. See saved page measurements."
            )
            continue
        if c.description:
            print(c.fetchall())
        else:
            print("update rows, ms before rollback", c.rowcount, ms)
        d.rollback()
duck = duckdb.connect()
# Use CSV to avoid loading the SQLite extension.
import csv

with open("transfer.csv", "w", newline="", encoding="utf8") as file:
    writer = csv.writer(file)
    cursor = d.execute("select * from report_jobpart")
    writer.writerow([col[0] for col in cursor.description])
    writer.writerows(cursor)
duck.execute("create table report_jobpart as from read_csv_auto('transfer.csv')")
Path("transfer.csv").unlink()
q = q.replace("date('2026-03-01')", "DATE '2026-03-01'").replace(
    "GROUP BY machine_id, technician", "GROUP BY machine_id,site,technician"
)
assert sorted(duck.execute(q).fetchall()) == expected
print(
    "DuckDB report ms",
    [elapsed(lambda: duck.execute(q).fetchall())[0] for _ in range(5)],
)
wide = sqlite3.connect(":memory:")
d.backup(wide)
wide.executescript(sql("wide"))
race(wide, "dimensions")
d.execute("create index ix_date on job(done_on)")
d.execute("create index ix_report_date on report_jobpart(done_on)")
race(d, "report")
d.close()
