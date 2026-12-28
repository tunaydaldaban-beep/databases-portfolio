# Reflection 06b · Choosing the failure mode

## Take-away

Two writers can both commit and still lose an increment. The important detail is whether the second writer uses the current value or an old copy.

## What was good?

The two-connection trial distinguishes an invisible uncommitted write from a blocked competing update.

## What was difficult?

The counter started at two. Each writer wanted to add one, yet the final value was three. One writer had calculated its replacement before the other committed. Updating the stored counter directly avoids that mistake.

## Exploration and show stoppers

The first benchmark favoured shelve for individual reads. SQLite still makes it easier to query saved filters across users and keep a single backup process.

## Interaction with peers and instructors

The test used two local connections. A useful next exercise with a partner would be to interrupt a server connection and check what the second user sees.

## How did you verify AI suggestions?

The two equivalent vendor filters produced different plans. Only the matching expression selected the index.

## Help and extra work

SQLite fallback evidence covers locking and stale writes. A PostgreSQL service outage was not measured.

[Module evidence](../Module06b/README.md)
