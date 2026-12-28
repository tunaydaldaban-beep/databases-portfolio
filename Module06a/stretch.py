import duckdb, sqlite3, os, time, statistics
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
d = duckdb.connect()
s = sqlite3.connect("history.db")
print(
    s.execute(
        "explain query plan select machine_id,site,technician,sum(part_price) from report_history group by machine_id,site,technician"
    ).fetchall()
)
expected = s.execute("select count(*),sum(part_price) from report_history").fetchone()
print("SQLite", expected, Path("history.db").stat().st_size)
for path, order, codec in [
    ("report_history.parquet", "", "snappy"),
    ("sorted.parquet", "order by done_on", "snappy"),
    ("report_zstd.parquet", "", "zstd"),
]:
    if path != "report_history.parquet":
        d.execute(
            f"copy (select * from 'report_history.parquet' {order}) to '{path}' (format parquet,compression {codec})"
        )
    assert (
        d.execute(
            "select count(*),sum(part_price) from read_parquet(?)", [path]
        ).fetchone()
        == expected
    )
    print(path, Path(path).stat().st_size, expected)
    print(
        d.execute(
            "select row_group_id,stats_min,stats_max from parquet_metadata(?) where path_in_schema='done_on' order by 1 limit 5",
            [path],
        ).fetchall()
    )
    for q in [
        "select sum(part_price) from read_parquet(?) where done_on >= '2026-03-01' and done_on < '2026-04-01'",
        "select machine_id,site,technician,sum(part_price) from read_parquet(?) group by all",
    ]:
        times = []
        for _ in range(6):
            t = time.perf_counter()
            rows = d.execute(q, [path]).fetchall()
            times.append(1000 * (time.perf_counter() - t))
        print(len(rows), "groups, median ms", round(statistics.median(times[1:]), 2))
