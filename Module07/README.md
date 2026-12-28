# ShiftScope · Where should one extra agent go?

**Download [ShiftScope.html](https://github.com/tunaydaldaban-beep/databases-portfolio/raw/refs/heads/main/Module07/ShiftScope.html)** and open it locally. Select an airport, a month and a minimum number of observations per hour. Export CSV saves the visible ranking, including the unknown and scheduled counts. [Evidence](docs/evidence.md) · [Slides](slides.html) · [Pitch](docs/pitch.md) · [Reflection](../Reflections/ref07.md)

Maya Chen manages a departure assistance desk. She can bring in one extra agent for one hour each day. Which hour had the most flights delayed by at least 15 minutes over a month?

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

Keep one local shifts.db. Each scheduled departure belongs to one carrier. The generated late flag preserves NULL. The index follows the equality filters and grouping hour. Exclude live predictions, bookings, passenger identities and cloud synchronization.

## Plan and roles

Tunay Daldaban · Independent prototype · 28 December 2026. The scope covers the data pipeline, query, verification and presentation materials. No team roles have been confirmed.

| 28 Dec work item | Implementation |
|---|---|
| Schema and FK | [schema.sql](schema.sql) |
| Import twice | [ingest.py](ingest.py) |
| Index, comparable plans | [verify.py](verify.py) |
| Bound query | [queries.sql](queries.sql) |
| Domain checks and automatic classification | Hour bounds, FK, generated late |
| Performance and size | [Run log](docs/run.txt) |
| Recovery and interface | Reject incomplete snapshots, preserve missing delays, [render](app.py) offline |
