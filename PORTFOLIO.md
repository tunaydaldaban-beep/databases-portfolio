# Running the portfolio

[Module index](README.md) · [Course workbook](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/00-index.md) · [Assessment](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/syllabus.md)

## Reproduce the experiments

From a checkout with [uv](https://docs.astral.sh/uv/) available, run the following command.

```sh
uv run --frozen python reproduce.py
```

The [runner](reproduce.py) uses a temporary directory to preserve the saved measurements. Allow at least 0.5 GB of temporary space. The first run may download Python and dependencies. The project uses Python 3.14 and the package versions in [uv.lock](uv.lock).

| Step | What to check |
|---|---|
| 01 | Generate 172,800 readings, load SQLite and check four lab queries and the evening inspection ranking against the CSV. [Shell](Module01/shell-power.md) and [Datasette](Module01/datasette.md) evidence is separate. |
| 02 | Reconstruct five defects, run 25 contract tests and check inheritance and the [diagram round trip](Module02/mermaid-lab.md). |
| 03 | Rebuild 240,000 order lines, compare indexes and run a local binding demonstration. The repeated queries can take a minute. |
| 04 | Check rejected writes, trigger timing and a repeated CSV. File permissions depend on the operating system. |
| 05 | Rebuild 200,000 lines, measure joins and updates, then remove the reporting index inside a transaction. |
| 06a | Compare 2 million rows, run the three extensions and rebuild the snapshot twice. |
| 06b | Verify JSON lookups, time session storage and run the SQLite two-writer exercise. No shared server is required. |
| 07 | Check a repeated import, independently count outcomes, compare index plans and validate the generated dashboard. |

## Show the project

Open [ShiftScope.html](Module07/ShiftScope.html) from the downloaded folder or use the [VS Code tasks](.vscode/tasks.json). The dashboard is a local snapshot. Rebuilding the database alone does not update it. Run the command pair below after an input change.

```sh
uv run --frozen python Module07/ingest.py
uv run --frozen python Module07/app.py --open
```

## Reading the results

The original Windows runs in Modules 1–3 record their own environments. The original engineering benchmarks in Modules 5 and 6 used Python 3.12.16, SQLite 3.55.0 and DuckDB 2.0.1 on Linux. The measurements in Modules 4 and 7 come from the [latest verification run](VERIFICATION.md) using the repository lockfile. Compare row counts and groups before comparing times. Different machines, parallelism and caches affect the timing.

The course workbook supplied the fixtures, study prompts and starter scripts for the database labs. The work extends them with replay tests, an independent result comparison, a staged refresh and the ShiftScope prototype. I used ChatGPT to understand database concepts and help write, test and edit the code and documentation. See the [verification log](Module07/docs/evidence.md) for examples. [Peer feedback](PEER-REVIEW.md) and [personal review drafts](Reflections/README.md) are kept separate.
