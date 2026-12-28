# 05 · Is a second copy worth maintaining?

From the repository root, run these commands in order. The benchmark recreates `Module05/normalize.db`.

```sh
uv run --frozen python Module05/anomalies.py
uv run --frozen python Module05/bench.py
uv run --frozen python Module05/drop.py
```

[Reflection](../Reflections/ref05.md) · [Model and anomalies](normalization-notes.md) · [Setup](setup.sql) · [SQL](report.sql) · [Plans and samples](output.txt) · [Index experiment](drop.txt)

The flat table, junction and reconstructed report each have 200,000 lines. The EXCEPT check found no missing lines. Both sides returned identical groups after fetching all rows. Each main race uses one warm-up and five alternating trials. The workbook's fixed March 1 cutoff selects part of the synthetic quarter. A rolling dashboard would parameterize the cutoff.

| Trial | 3NF | Report |
|---|---:|---:|
| 350 groups, median ms | 56.622 | 51.186 |
| Vendor and region, 3,500 groups, median ms | 96.319 | 59.680 |
| Date indexes available, median ms | 60.726 | 49.767 |
| Site change, rows | 1 | 4,000 |
| One update before rollback, ms | 0.192 | 7.131 |
| Table pages, bytes | 4,071,424 | 11,091,968 |

The planner scanned job_part and looked up parents by key. A separate trial removed the machine index inside a transaction and compared all 350 groups before rolling back. A sequential scan took 35.758 ms versus 53.296 ms walking the index and retrieving rows. Both returned 350 groups totalling 722,610. DuckDB ran the same report in 7.504 ms median after loading it in memory. That excludes transfer cost and does not establish how fast a normalized DuckDB join would be.

## Memo to operations

Keep the 3NF tables as the source of truth and serve the simple dashboard directly from them. A 56.622 ms response fits a 30-second refresh and a site move touches one row. The wider report saves about 37 ms by eliminating repeated dimension lookups but costs more storage and extra writes. If demand grows, build a separate reporting snapshot after each shift and swap it in a transaction after comparing counts and totals. Display its refresh time and fall back to the live query when the snapshot is overdue. For recurring historical scans, test the [Parquet route](../Module06a/README.md).
