# Reflection 06a · The same month in two engines

## Take-away

A fast result matters only after reproducing every group. Compare values before measuring speed.

## What was good?

The two million source rows and 21 million cost total survived two rebuilds.

## What was difficult?

SQLite and DuckDB reverse the strftime arguments. A null month could silently combine unrelated periods.

## Exploration and show stoppers

Sorting the data narrowed row groups. Zstd saved space but the dashboard took longer.

## Interaction with peers and instructors

A useful review question is whether a stale report beats a slow report. For current cost approvals the live report wins.

## How did you verify AI suggestions?

The cross-engine runner checks all 1,500 month and machine groups. It distinguishes part lines from unique jobs.

## Help and extra work

The refresh check, JSON join and compression experiment cover the reporting boundary. The alerting schedule remains a proposal.

[Module evidence](../Module06a/README.md)
