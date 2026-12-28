"""Stage a complete history snapshot before replacing the last good file."""

import argparse, csv, sqlite3, time, tempfile
from pathlib import Path
import duckdb

parser = argparse.ArgumentParser()
parser.add_argument("--check", action="store_true")
args = parser.parse_args()
start = time.perf_counter()
base = Path(__file__).resolve().parent
db = sqlite3.connect((base / "history.db").as_uri() + "?mode=ro", uri=True)
db.execute("BEGIN")
source = db.execute("select count(*),sum(part_price) from report_history").fetchone()
with tempfile.TemporaryDirectory(dir=base) as tmp:
    stage = Path(tmp) / "stage.parquet"
    path = Path(tmp) / "source.csv"
    with path.open("w", encoding="utf8", newline="") as f:
        writer = csv.writer(f)
        cur = db.execute("select * from report_history")
        writer.writerow([col[0] for col in cur.description])
        writer.writerows(cur)
    db.close()
    with duckdb.connect() as d:
        d.read_csv(str(path), header=True).write_parquet(str(stage))
        result = d.execute(
            "select count(*),sum(part_price) from read_parquet(?)", [str(stage)]
        ).fetchone()
    print(
        "SQLite",
        source,
        "Parquet",
        result,
        "bytes",
        stage.stat().st_size,
        "ms",
        round((time.perf_counter() - start) * 1000),
    )
    if args.check and result != source:
        raise SystemExit(1)
    stage.replace(base / "report_history.parquet")
