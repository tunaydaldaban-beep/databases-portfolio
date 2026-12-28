# To Lea Winter and Yasmin Kaya

Keep sensor ingestion and lookups on SQLite, where 1,000 point reads took 1.7 ms. Move the historical report to DuckDB over Parquet, where the dashboard fell from 1,348.9 to 12.8 ms. The original Parquet file occupied 2,320,560 bytes against SQLite's 112,685,056, and Zstd reduced the export to 1,384,158 bytes. Schedule refresh.py --check nightly after the shift under operations ownership. It takes a consistent SQLite snapshot, stages a new file and checks counts and cost before replacement. On failure, retain the last successful version, label its age and alert the shift lead when the last success is over 24 hours old. A silent failure could make recent maintenance appear free, so use the slower live report for decisions requiring current figures. Equal totals can miss swapped machine IDs, offsetting errors or a stale source, so check the source watermark independently.

## Two consecutive checked rebuilds

[Raw output](refresh.txt) · [Implementation](refresh.py)

| Run | SQLite rows / sum | Parquet rows / sum | Bytes | ms |
|---|---|---|---:|---:|
| 1 | 2,000,000 / 21,000,000 | 2,000,000 / 21,000,000 | 2,466,396 | 5,327 |
| 2 | 2,000,000 / 21,000,000 | 2,000,000 / 21,000,000 | 2,466,396 | 4,854 |

The rebuild reads the expanded SQLite table. Row ordering and group boundaries can change the byte size relative to the original expansion. The schedule and alert are proposed operational steps.
