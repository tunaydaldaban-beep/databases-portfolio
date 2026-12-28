from pathlib import Path
import sqlite3, statistics, time

here = Path(__file__).parent
db = sqlite3.connect(here / "normalize.db")
query = (here / "report.sql").read_text(encoding="utf8").split(";")[1]
db.execute("begin")
db.execute("drop index if exists ix_report_date")
for i in range(2):
    if i:
        db.execute("drop index ix_report_machine")
    print(db.execute("explain query plan " + query + " " * i).fetchall())
    times = []
    for _ in range(6):
        start = time.perf_counter()
        rows = db.execute(query).fetchall()
        times.append((time.perf_counter() - start) * 1000)
    if i == 0:
        expected = sorted(rows)
        assert len(expected) == 350
    else:
        assert sorted(rows) == expected
        print("All 350 groups match after dropping the index.")
    print(len(rows), sum(r[-1] for r in rows), round(statistics.median(times[1:]), 3))
db.rollback()
