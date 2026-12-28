# 04 · What should happen when a sensor retries?

Run `uv run python Module04/ingest.py` from the root. This resets the demo tables. Pass a CSV path after the script name to ingest another batch without resetting. [Schema](schema.sql) · [Examples](examples.sql) · [UPSERT](upsert.sql) · [Exact errors and results](output.txt)

The loose table accepted 9000, 'hot' and a bogus metric. STRICT rejects text that cannot become a number. CHECK bounds the numeric domain and interval. NOT NULL and the machine/metric unique pair protect entity identity. The FK rejects sensor 99. Enable it on **each** connection. The generated energy_j follows the workbook formula, but degrees Celsius times seconds do not measure joules. A real energy calculation would need power in watts.

## What happens to a correction?

The sensor and timestamp identify one sample. The first import corrected 41.5 to 41.7. After each of two imports the database contained three readings, one alarm and one audit record. Only a change to the measured value belongs in the value audit. Correcting the interval still changes the stored interval.

A new vibration reading at 2.7 mm/s raised an alarm. A reading at exactly 2.0 did not. The original insert trigger missed a correction from 2.0 to 2.7 because SQLite handled the conflict as an update. A second trigger now records each upward crossing. In the [correction test](ingest.py), replaying 2.7 and raising it to 2.9 produced no extra alarm. The fall to 1.4 preserved the first alarm, and the rise to 2.1 created a second.

## Cost of the insert trigger

| Alarm timing | 10,000 high readings, ms | Alarms after one replay |
|---|---:|---:|
| Off | 28.57 | 0 |
| AFTER | 45.34 | 10,000 |
| BEFORE | 37.59 | 10,001 |

In this in-memory run, AFTER added 16.77 ms for 10,000 inserts. The important difference shows up on replay. BEFORE sees the attempted insert before conflict resolution and creates a duplicate alarm. AFTER fires only for an accepted insert.

## Who can read the data?

The machine_health view exposes grouped peaks and counts, but a file holder can still read raw tables. Both `chmod 444 Module04/edge.db` and opening `file:Module04/edge.db?mode=ro` rejected DELETE in the Linux run, and the script restored owner write access. That is suitable for a single trusted device with restricted directory access. For multiple tenants use a server such as PostgreSQL with authenticated roles, GRANT on the view and row policies where needed.

[Reflection](../Reflections/ref04.md)
