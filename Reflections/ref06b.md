# Reflection 06b · Choosing the failure mode

## Take-away

A flexible vendor document, a session lookup and a shared counter need different guarantees.

## What was good?

The two-connection trial distinguishes an invisible uncommitted write from a blocked competing update.

## What was difficult?

An atomic increment reached two after retry. A stale replacement later lost a change even though both writers committed.

## Exploration and show stoppers

The faster shelve reads cost a second persistence mechanism. SQLite keeps filters and operating records together.

## Interaction with peers and instructors

The defence questions are self-review. A shared-server trial with another user would test network recovery.

## How did you verify AI suggestions?

The two equivalent vendor filters produced different plans. Only the matching expression selected the index.

## Help and extra work

SQLite fallback evidence covers locking and stale writes. A PostgreSQL service outage was not measured.

[Module evidence](../Module06b/README.md)
