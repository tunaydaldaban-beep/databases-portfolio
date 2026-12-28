# Reflection 04 · Retries and alarms

## Take-away

A unique reading key prevents duplicate samples. Trigger timing decides whether a replay also duplicates the alarm.

## What was good?

Counting three tables caught side effects that a readings-only check would miss.

## What was difficult?

BEFORE produced 10,001 alarms after a single replay. Conflict resolution happened too late to prevent the extra row.

## Exploration and show stoppers

The 2.0 threshold and the 2.7 to 1.4 correction separate equality, alarm and audit behaviour.

## Interaction with peers and instructors

Isa’s earlier distinction between a relationship and its enforcement applies here. Sensor 99 is the concrete test.

## How did you verify AI suggestions?

An UPSERT with an unconditional update can create a useless audit event. Two CSV passes now leave one audit row.

## Help and extra work

The trigger timing experiment and read-only connection demonstrate enforcement. An upward correction still needs an explicit update policy.

[Module evidence](../Module04/README.md)
