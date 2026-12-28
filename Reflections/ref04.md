# Reflection 04 · Retries and alarms

## Take-away

One sample can produce two alarms even when its key is unique. Counting the readings alone would have missed the problem.

## What was good?

The second CSV import left the same three readings, one alarm and one audit entry. Those three counts make a useful test for retries.

## What was difficult?

BEFORE produced 10,001 alarms after a single replay. Conflict resolution happened too late to prevent the extra row.

## Exploration and show stoppers

A reading corrected from 2.0 to 2.7 mm/s needs an alarm too. The insert trigger missed it because the sample already existed. The new update trigger fires only when the value crosses the threshold.

## Interaction with peers and instructors

Isa’s comment on Module 2 about enforcing relationships applies here too. Inserting a reading for sensor 99 fails when the connection enforces foreign keys.

## How did you verify AI suggestions?

The first test checked a repeated CSV. A separate test then changed only the interval and checked the old and new values in every audit row. It caught an unnecessary audit entry.

## Help and extra work

The tests cover when an alarm should appear. One question remains for the operator. Should correcting a high value down to 1.4 mark the old alarm as resolved? The database currently keeps it as history.

[Module evidence](../Module04/README.md)
