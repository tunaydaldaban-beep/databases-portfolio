# Module06a/to_parquet.py — run with:  uv run python Module06a/to_parquet.py
"""200k CSV -> 2M-row Parquet. DuckDB does the expansion, no database server involved."""

import duckdb
from pathlib import Path

here = Path(__file__).parent
csv_path = here / "report_jobpart.csv"
parquet = here / "report_history.parquet"

con = duckdb.connect()  # in-process, embedded — nothing to start
con.execute(
    """
    COPY (
      SELECT r.job_id + k * 1000000 AS job_id, r.machine_id, r.site,
             r.technician, r.part_no, r.part_price,
             CAST(r.done_on AS DATE) + CAST(k * 91 AS INTEGER) AS done_on
      FROM read_csv_auto($source, header = true, encoding = 'utf-8') r,
           range(0, 10) t(k)
    ) TO $destination (FORMAT parquet)
""",
    {"source": str(csv_path), "destination": str(parquet)},
)

print(
    "parquet rows:",
    con.execute("SELECT COUNT(*) FROM read_parquet(?)", [str(parquet)]).fetchone()[0],
)
print("parquet MB  :", round(parquet.stat().st_size / 1e6, 2))
