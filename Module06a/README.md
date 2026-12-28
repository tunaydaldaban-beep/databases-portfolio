# 06a · Two million maintenance lines

[Memo and refresh](duckdb-notes.md) · [Raw race](race.txt) · [Measured plan](plan.txt) · [Boundary](boundary.txt) · [Extensions](stretch.txt) · [Reflection](../Reflections/ref06a.md)

Start with the [Module 5 database](../Module05/README.md). From the repository root, run the following commands.

```sh
uv run --frozen python Module06a/prepare.py
uv run --frozen python Module06a/to_parquet.py
uv run --frozen python Module06a/race.py
uv run --frozen python Module06a/plan.py
uv run --frozen python Module06a/boundary.py
uv run --frozen python Module06a/json_read.py
uv run --frozen python Module06a/stretch.py
uv run --frozen python Module06a/refresh.py --check
uv run --frozen python Module06a/refresh.py --check
```

The first two scripts expand the same 200,000 lines ten times, shifting the dates by 91 days each time. The first fetch from each engine doubles as a warm-up and a check that the sorted results agree. Five timed runs per engine follow in alternating order. SQLite takes the format string first in `strftime`. Reversing the arguments loses the month. Here `COUNT(*)` counts part lines, so a job using ten parts contributes ten rows.

| Query | SQLite median [range] ms | DuckDB median [range] ms | Ratio |
|---|---:|---:|---:|
| Dashboard, 350 groups | 1348.9 [1295.6–1525.9] | 12.8 [10.3–13.8] | 105.0× |
| Monthly, 1,500 groups | 1543.5 [1476.9–1684.7] | 28.6 [26.3–100.1] | 54.0× |

**Dominant measured operator in plan.py: Hash Group By**, 130 ms accumulated across workers versus 80 ms for the Parquet scan. Four projected columns feed two million rows into 350 groups. Parallel times overlap, so they exceed 61.7 ms wall time. SQLite predicts a scan and a temporary grouping tree. EXPLAIN ANALYZE actually executes. Use the measured end-to-end race to budget report time.

| boundary.py, 1,000 operations | SQLite ms | DuckDB ms |
|---|---:|---:|
| Insert loop | 1.2 | 1092.8 |
| Point lookups | 1.7 | 568.4 |
| executemany, explicit transaction | 0.59 | 252.4 |

The original loop uses SQLite's implicit transaction and DuckDB autocommit. Startup, binding and transaction overhead matter. Even with a batch on both sides, the small writes favour SQLite. The tests use memory databases and do not measure crash durability.

## Three extensions

1. json_read.py joins three JSON records by machine. [Each total is 420,000](json_read.txt). An inner join omits unlisted machines.
2. stretch.py verifies 2,000,000 lines and 21,000,000 total on each copy. Sorting narrows the first group's dates from Jan 2026–Jun 2028 to Jan 1–Feb 25, 2026. The March scan fell from 2.37 to 1.39 ms. Groups outside the filter can be skipped.
3. Zstd shrank 2,320,560 bytes to 1,384,158. The warm dashboard median increased from 7.57 to 9.83 ms in this separate run. Choose compression for space and test CPU cost.

The last two commands check that a second refresh preserves the row count and total cost. Run the compression experiment first because the refresh replaces the original Parquet layout.
