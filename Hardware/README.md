# Data sources and equipment

The database labs run on a laptop. No sensor kit or wiring is needed to reproduce the experiments. The work uses seeded telemetry, short CSV fixtures and a historical public dataset.

| Input | Origin | First check |
|---|---|---|
| Machine telemetry | [Seeded generator](../module-01/generate_telemetry.py) | Count readings per machine and check the shift boundary. |
| Edge readings | [CSV fixture](../Module04/readings.csv) | Ingest twice and count alarms. |
| Maintenance history | [Synthetic job and part tables](../Module05/setup.sql) | Compare the source and normalized row counts. |
| Scheduled departures | [NYC flight extract](../Module07/extract.py) | Compare recorded departures with scheduled totals. |

[Reproduction guide](../PORTFOLIO.md)
