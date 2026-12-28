# 06b · An engine decision for Kortmann

[JSON plans](json.txt) · [20,000 sessions](kv.txt) · [Two writers](writers.txt) · [Project ticket](project-ticket.md) · [Reflection](../Reflections/ref06b.md)

Run json_bench.py, kv_compare.py and writers.py separately. The measured concurrency test uses the workbook's SQLite fallback. No class PostgreSQL credentials or server results are assumed.

| Workload | Choice and evidence | Cost and failure |
|---|---|---|
| Month-end | DuckDB over Parquet. Monthly scan 1,543.5 → 28.6 ms in [06a](../Module06a/race.txt). | Operations owns the nightly copy. Flag stale totals and rebuild. |
| Sensor writes | Local SQLite, FK and CHECK enabled, atomic commit per batch. [Two replays](../Module04/output.txt) kept 3 readings and one alarm. | One writer. Keep the batch until commit and retry safely after failure. |
| Vendor changes | SQLite with validated JSON. On 1,000 devices json_extract used ix_device_vendor while ->> scanned. | Both expressions returned 334 names. The planner only matched the indexed expression. Validate required fields separately or filters can miss devices. |
| Session filters | SQLite key/value table. For 20k writes/reads SQLite took 32/119 ms and shelve 65/57 ms. | Accept slower reads to retain one backup and transaction system. Lost filters reset to defaults. |
| Shared editing | Use PostgreSQL if remote editing becomes necessary. In the SQLite trial the competing update hit a lock. | Maintain service, users and connectivity. An outage can stop every client. |

**Only one engine?** Choose SQLite. The first pressure point in a shared deployment is concurrent writing. For a single machine the monthly scan still finishes in about 1.5 seconds.

## Defence notes

A second reader saw zero during the first uncommitted increment. The competing writer failed with database is locked. Retrying the relative update after commit reached two. A stale replacement left three instead of four. A server offers shared authentication and row locks, but adds connection management and a network failure mode. The server comparison is architectural. The evidence is local.

ACID ties a batch and its constraints to a commit. A BASE-style replica could show an older total while converging. During a network partition a distributed service cannot promise both current linearizable reads and a response from every nonfailed node. Preserve the local transaction and label cached reports with their age.

A document tolerates new vendor fields and needs explicit path checks. A key-value lookup avoids a schema for an opaque session. Relational keys prevent orphan machine readings and support joins across records. Spreadsheets would need separate coordination to enforce those checks. The measured session results replace a provisional speed-only choice of shelve. A smaller operational footprint wins here. These are self-review questions, with no attributed pod exchange.
