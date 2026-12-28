# Verification · 28 December 2026

A fresh run of `uv run --frozen python reproduce.py` passed **27 script invocations** in temporary folders. The run used Linux, Python 3.14.11, SQLite 3.55.0 and DuckDB 1.5.6. The [output](verification.txt) preserves this run separately from earlier measurements. Temporary folder names are shortened.

| Lab | Observable result |
|---|---|
| 01 | 172,800 readings. SQL and the CSV recount agreed on all four lab queries and the [evening inspection ranking](Module01/story-seed.md). |
| 02 | All 25 contract tests passed. The schema reconstruction retained four relationships but lost the price check. |
| 03 | The benchmark checked query results at each index stage. The bound lookup treated the demonstration input as literal data. |
| 04 | A replay produced 10,001 alarms with BEFORE and 10,000 with AFTER. The correction test captured both upward crossings and all four vibration value changes. |
| 05 | The basic query agreed across 350 groups and the additional joins across 3,500. Dropping the index preserved all 350 groups. |
| 06a | SQLite and DuckDB agreed on 350 dashboard and 1,500 monthly groups. Two refreshes preserved 2,000,000 rows and a cost sum of 21,000,000. |
| 06b | Both JSON expressions returned 334 devices. The two session stores agreed on all 20,000 records. A malformed document failed validation. The SQLite fallback reproduced a blocked write and a stale update. |
| 07 | Importing 336,776 rows again changed zero records. The median query took 20.843 ms before indexing and 0.920 ms after. Two bad flight batches and six invalid airline files preserved the previous snapshot. |

## Dashboard checks

The [snapshot check](Module07/check_snapshot.py) compares three airports, twelve months and four thresholds with SQL. A separate Chromium test with Turkish language preferences checked the rendered table for all 144 settings, the initial CSV export, the empty state and the English labels. At nine viewport widths from 320 to 1,440 pixels the page and results panel fit horizontally. On small screens the CSV retains the extra columns.

## Scope

The browser check runs separately from the Python runner. Local tests do not cover a class PostgreSQL service, a live pod review, or the team presentation. The [Module 1 toolbox](Module01/toolbox.md) distinguishes the local Datasette run from the browser-only Lite exercise.
