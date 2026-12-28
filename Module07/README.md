# ShiftScope · Where should one extra agent go?

**Download [ShiftScope.html](https://github.com/tunaydaldaban-beep/databases-portfolio/raw/refs/heads/main/Module07/ShiftScope.html)** and open it locally. Select an airport, a month and a minimum number of observations per hour. Export CSV saves the visible ranking, including the unknown and scheduled counts. [Evidence](docs/evidence.md) · [Slides](slides.html) · [Pitch](docs/pitch.md) · [Reflection](../Reflections/ref07.md)

Maya Chen manages a departure assistance desk at Newark. She can move one extra agent to the desk for an hour each day. Which scheduled hour accounted for the most departures at least 15 minutes late in a given month?

The industrial engineering question is how to allocate one hour of staff time. As in the [machine inspection example](../Module01/story-seed.md), choosing one slot means leaving the others with their usual cover.

In July 2013 at Newark, the hour starting at **17:00** had 368 delayed departures. The 20:00 hour had a higher delay rate (54.3% versus 49.4%) but only 309 delayed flights. If each disruption means another group of passengers needing help, 17:00 is the better choice. Actual passenger counts and queue lengths would let us test that assumption.

![ShiftScope dashboard with the Newark result](docs/dashboard.png)

## Rebuild from the portfolio root

```sh
uv run python Module07/ingest.py
uv run python Module07/verify.py
uv run python Module07/app.py --open
```

Plain Python with SQLite 3.37+ also works. No network, packages or server are required for these commands. The browser filters a portable snapshot generated from 36 bound SQL queries. Refresh it after changing the database.

## Data and design

[nycflights13 0.0.3](https://pypi.org/project/nycflights13/0.0.3/) distributes 2013 NYC flight records under CC0. [Original variable definitions](https://nycflights13.tidyverse.org/reference/flights.html). The included compressed projection preserves source order and five columns. Recreate it optionally with `uv run --with nycflights13==0.0.3 python Module07/extract.py`. A row number is stable only for this fixed release. A new release needs a fresh database and a revised input contract.

```mermaid
erDiagram
 AIRLINE ||--o{ DEPARTURE : operates
 AIRLINE {
  text code PK
  text name
 }
 DEPARTURE {
  int source_row PK
  text carrier FK
  text origin
  int month
  int hour
  int delay
  int late
 }
```

One local `shifts.db` file stores the 16 carriers and 336,776 departures. Each departure has one carrier. The generated `late` flag keeps missing delays as NULL. The index begins with airport and month so the matching rows are grouped by hour.

**Out of scope** are live forecasts, bookings, passenger identities and cloud synchronisation.

## Plan and roles

Tunay Daldaban owns this independent prototype. The product owner, process keeper and pod leads for a group submission remain unconfirmed. The table records the work in this repository.

| Work | Owner | Date | Result |
|---|---|---|---|
| Schema | Tunay | 28 Dec 2026 | [Foreign key from departure to airline](schema.sql) |
| Repeatable import | Tunay | 28 Dec 2026 | [Load the pinned extract twice](ingest.py) and require zero changes on replay |
| Index | Tunay | 28 Dec 2026 | [Compare every result before and after indexing](verify.py) |
| Parameters | Tunay | 28 Dec 2026 | [Bind airport, month and minimum sample size](queries.sql) |
| Integrity | Tunay | 28 Dec 2026 | Reject invalid hours and generate the late flag at 15 minutes |
| Evaluation | Tunay | 28 Dec 2026 | [Timing, query plans and database size](docs/evidence.md) |
| Recovery and interface | Tunay | 28 Dec 2026 | [Keep the previous snapshot](check_snapshot.py) after bad input and [render the dashboard](app.py) offline |

**Revision after testing.** Checking only the flight count left a gap. A previous import could supply a carrier missing from the next file. The loader now checks the airline file before writing and rejects any missing, repeated or unexpected code.

[Presentation notes](docs/pitch.md) · [Project brief](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/07-final-project-studio.md)
