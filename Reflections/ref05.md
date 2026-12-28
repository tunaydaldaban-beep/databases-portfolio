# Reflection 05 · Paying for duplicated facts

## Take-away

A part number gives the current catalogue price. To find out what a job cost last year, the line also needs the price paid at the time.

## What was good?

Moving one machine to a new site changed one row in the normalised tables and 4,000 in the report. That made the cost of keeping a second copy much easier to judge.

## What was difficult?

Dropping the machine index made this report faster, from 53.296 to 35.758 ms. The plan showed why. Walking the index still required looking up the table rows, while the alternative read the table in sequence.

## Exploration and show stoppers

Adding vendor and region made the benefit of removing joins easier to measure.

## Interaction with peers and instructors

One question for a pod review is how old a report can be before it becomes misleading. A shift-old report may be fine for a trend, but a purchase approval needs current prices.

## How did you verify AI suggestions?

The small sample suggested a fixed technician per machine. The generated jobs supply a counterexample.

## Help and extra work

The wider join and DuckDB experiments test the design beyond the base workload. A production trial should include refresh cost.

[Module evidence](../Module05/README.md)
