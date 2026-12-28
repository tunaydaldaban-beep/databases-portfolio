# Reflection 06a · The same month in two engines

## Take-away

The first useful number was 1,500. That is how many monthly machine groups had to match before the timings meant anything.

## What was good?

Both refreshes preserved two million lines and a total cost of 21 million. The monthly comparison also checked where those costs ended up.

## What was difficult?

SQLite and DuckDB reverse the strftime arguments. A null month could silently combine unrelated periods.

## Exploration and show stoppers

Sorting by date let the March query skip some row groups. Compressing the file saved nearly a megabyte, but the dashboard took longer to read it.

## Interaction with peers and instructors

I would ask the shift lead how long they can use yesterday’s totals after a refresh fails. For a purchase approval, the current figures are worth the wait.

## How did you verify AI suggestions?

The cross-engine runner checks all 1,500 month and machine groups. It distinguishes part lines from unique jobs.

## Help and extra work

The refresh check, JSON join and compression experiment cover the reporting boundary. The alerting schedule remains a proposal.

[Module evidence](../Module06a/README.md)
