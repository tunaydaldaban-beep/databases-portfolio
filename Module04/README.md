# 04 · What should happen when a sensor retries?

Run `uv run python Module04/ingest.py` from the root. This resets the demo tables. Pass a CSV path after the script name to ingest another batch without resetting. [Schema](schema.sql) · [Examples](examples.sql) · [UPSERT](upsert.sql) · [Exact errors and results](output.txt)

The loose table accepted 9000, 'hot' and a bogus metric. STRICT rejects text that cannot become a number. CHECK bounds the numeric domain and interval. NOT NULL and the machine/metric unique pair protect entity identity. The FK rejects sensor 99. Enable it on **each** connection. The generated energy_j follows the workbook formula, but degrees Celsius times seconds do not measure joules. A real energy calculation would need power in watts.

The sensor and timestamp identify a sample. A correction changed 41.5 to 41.7. Repeating the CSV left three readings, one alarm and one audit record both times. The update predicate avoids recording a no-op. A 2.7 mm/s insert fired the alarm, 2.0 did not. Correcting 2.7 to 1.4 recorded the change while retaining the historical alarm. The insert trigger alone cannot catch a later correction upward.

| Alarm timing | 10,000 high readings, ms | Alarms after one replay |
|---|---:|---:|
| Off | 23.26 | 0 |
| AFTER | 32.21 | 10,000 |
| BEFORE | 30.02 | 10,001 |

In this single in-memory run, AFTER added 8.95 ms. BEFORE sees the attempted row before conflict resolution, creating a false duplicate. Keep AFTER for accepted inserts.

## Who can read the data?

The machine_health view exposes grouped peaks and counts, but a file holder can still read raw tables. Both `chmod 444 Module04/edge.db` and opening `file:Module04/edge.db?mode=ro` rejected DELETE in the Linux run, and the script restored owner write access. That is suitable for a single trusted device with restricted directory access. For multiple tenants use a server such as PostgreSQL with authenticated roles, GRANT on the view and row policies where needed.

[Reflection](../Reflections/ref04.md)
