# Comparing two published dashboards

| Windows run | SQLite | Baseline ms | Date only | Date + order | All three |
|---|---|---:|---:|---:|---:|
| [Tunay](benchmark.md) | 3.53.1 | 192.272 | 101.945 | 868.982 | 802.751 |
| [Isa](https://github.com/isa-babayev-ibabayev/databases-portfolio/blob/main/module-03/task2-benchmark.md) | 3.50.4 | 160.880 | 154.833 | 1429.524 | 1514.062 |

Both baselines scan OrderLine. Date plus order starts with an order date range and repeatedly searches order lines. The dashboard then took about 4.5× and 8.9× the respective baselines. A selective day lookup benefits from the index, while the broad report pays for many probes. The three-sample and five-sample runs use different environments, so attributing the difference to SQLite version alone would need a controlled rerun.

This is a comparison of published results. No new peer meeting is implied.
