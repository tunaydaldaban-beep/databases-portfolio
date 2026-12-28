# Reflection 05 · Paying for duplicated facts

## Take-away

Identify the grain of a row before selecting a key. Catalogue price and historical cost answer different questions.

## What was good?

Equal sorted output established a fair race. The one-row versus 4,000-row update makes the cost of duplication concrete.

## What was difficult?

The report index turned a simple scan into a more expensive traversal. Checking the plan explained the 53.296 to 35.758 ms change.

## Exploration and show stoppers

Adding vendor and region made the benefit of removing joins easier to measure.

## Interaction with peers and instructors

Review question for a pod partner: would a shift-old report be acceptable for a purchase approval? For a purchase, use current prices.

## How did you verify AI suggestions?

The small sample suggested a fixed technician per machine. The generated jobs supply a counterexample.

## Help and extra work

The wider join and DuckDB experiments test the design beyond the base workload. A production trial should include refresh cost.

[Module evidence](../Module05/README.md)
