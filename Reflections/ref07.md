# Reflection 07 · Staffing with incomplete observations

## Take-away

At Newark, 54.3% of measured departures were late at 20:00, compared with 49.4% at 17:00. Choosing the higher percentage would have sent the extra agent to an hour with 59 fewer delayed flights across July.

## What was good?

The missing observations raised a fair question about the ranking. Even the most generous estimate for the next hour gives 352 delays. The 17:00 hour already has 368 confirmed.

## What was difficult?

Source position is stable only within a fixed release. Reordering the extract would invalidate that assumption.

## Exploration and show stoppers

Changing just the airport from Newark to JFK moves the first choice from 17:00 to 19:00. With a higher minimum sample size, some months have no eligible hours. The dashboard explains how to widen the search.

## Interaction with peers and instructors

The question for a reviewer is whether a delayed flight is a reliable proxy for desk workload. Comparing passenger counts with actual desk visits would help answer it.

## How did you verify AI suggestions?

A separate CSV pass checked each airport and month. A smaller test made the denominator easier to explain. With delays of 14 minutes, 15 minutes and one missing value, one of two measured flights was late. The rate is 50%.

## Help and extra work

The offline dashboard makes it possible to show the result without a network connection. It still cannot tell us how many passengers actually asked for help. That is the first measurement to collect before changing a real rota.

[Module evidence](../Module07/README.md)
