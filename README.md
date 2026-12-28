# Databases portfolio · Tunay Daldaban

Industrial Engineering · Hochschule Bielefeld, Gütersloh

[Course workbook](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/00-index.md) · [Engineering log](Reflections/README.md) · [Peer feedback](PEER-REVIEW.md) · [Reproduction guide](PORTFOLIO.md) · [Test results](VERIFICATION.md)

## ShiftScope · When does the departure desk need backup?

A shift manager can assign one extra agent for one hour. In July 2013, the busiest hour for delayed departures at Newark began at **17:00**. Across the month, 368 flights in that hour left at least 15 minutes late. At JFK, the peak came two hours later.

[Download the offline dashboard](https://github.com/tunaydaldaban-beep/databases-portfolio/raw/refs/heads/main/Module07/ShiftScope.html) and open it in a browser. Change the airport, month or minimum sample size, then export the filtered table as CSV. The file works offline.

[![ShiftScope showing 368 late flights at Newark in the 17:00 hour](Module07/docs/dashboard.png)](Module07/README.md)

[Project design](Module07/README.md) · [SQL and measured results](Module07/docs/evidence.md) · [Presentation](Module07/docs/pitch.md)

## Modules

| Lab | Question | Evidence |
|---|---|---|
| [01 · Local databases](Module01/README.md) | Does the evening filter exclude exactly 18:00? | [Verification](module-01/ai-verification.md) · [Datasette](Module01/datasette.md) |
| [02 · Data contracts](Module02/README.md) | Which rules survive a diagram round trip? | [Five defects](Module02/integrity-audit.md) · [Schema check](Module02/mermaid-lab.md) |
| [03 · Query plans](Module03/README.md) | Why did two indexes slow down the same report? | [Benchmark](Module03/benchmark.md) · [Comparison with Isa](Module03/comparison.md) |
| [04 · Constraints and triggers](Module04/README.md) | Can a retry produce a second alarm? | [Trigger tests](Module04/output.txt) |
| [05 · Normalization](Module05/README.md) | How much does a second copy cost to maintain? | [Dependencies](Module05/normalization-notes.md) · [Measurements](Module05/output.txt) |
| [06a · DuckDB and Parquet](Module06a/README.md) | Which work belongs outside the operational database? | [Two million lines](Module06a/race.txt) · [Refresh checks](Module06a/duckdb-notes.md) |
| [06b · Engine choice](Module06b/README.md) | What happens when two writers compete? | [Locking test](Module06b/writers.txt) · [Project ticket](Module06b/project-ticket.md) |
| [07 · ShiftScope](Module07/README.md) | Which hour has the most delayed departures? | [Query](Module07/queries.sql) · [Evidence](Module07/docs/evidence.md) |

## Run from the repository root

With [uv](https://docs.astral.sh/uv/) installed, run the following command to check all seven modules in a temporary directory. The original database files and recorded benchmarks stay untouched.

```sh
uv run --frozen python reproduce.py
```

In VS Code, **Ctrl+Shift+B** rebuilds ShiftScope and opens it in the browser. For the complete run, choose **Terminal → Run Task → Portfolio: verify all modules**.

## Collaboration

[Isa Babayev](https://github.com/isa-babayev-ibabayev/databases-portfolio) was my pod partner for the early labs. The [review notes](PEER-REVIEW.md) link his comments. ShiftScope is an independent prototype. The presentation files are preparation material.
## AI assistance

I did most of the work and reviewed and checked all of it. I used AI as an assistant; specific uses are documented in the module records.
