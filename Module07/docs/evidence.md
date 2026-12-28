# ShiftScope · Verification record

[Raw run](run.txt) · [Test code](../verify.py) · [Query](../queries.sql)

## Index

The [query](../queries.sql) ranks scheduled hours by late departures. For Newark in July the minimum is 100 flights with a recorded delay per hour, including flights that left early or on time. Both tests used the same 336,776-row in-memory copy. Each started with one untimed fetch and measured nine more. The full rankings matched.

| Stage | SQLite plan | Median |
|---|---|---:|
| Before | SCAN departure, temp trees for grouping and ordering | 20.843 ms |
| After | SEARCH departure USING INDEX ix_shift (origin=? AND month=?), temp tree for ordering | 0.920 ms |

The index groups matching hours together. The final ordering still depends on aggregate counts. These are warm local timings. A separate CSV recount matched all 36 airport/month combinations. At Newark, 368 of the 745 departures with a recorded delay in the 17:00 hour were late. Another 28 had no delay data. Even if every other eligible hour counted all its unknowns as late, the strongest challenger would have 352. The [verification script](../verify.py) checks the resulting 16-flight margin.

## Injection

An isolated two-row label table compared `"SELECT name FROM label WHERE name='"+value+"'"` to `execute("SELECT name FROM label WHERE name=?", (value,))`. A fixed test string containing a quote and a true condition returned A and B in the naive case and no rows with binding. The application uses only bound filter values. The browser receives numeric aggregates.

## Integrity

The database rejected carrier `XX` because it had no matching airline. The hour check rejected `24`. The loader reported the row numbers of the malformed delay and the short row. In a separate three-row test, delays of 14, 15 and NULL minutes gave late flags of 0, 1 and NULL. That gives one late flight out of two observed, or 50%. A missing delay alone cannot tell us whether the flight was punctual or cancelled.

The [snapshot tests](../check_snapshot.py) start with a known flight and 16 existing airlines. A short batch, a malformed delay and six invalid airline files all leave the original rows intact. The same script checks 144 dashboard filter combinations against SQL. See the [latest run](../../verification.txt) for these checks.

## AI verification log

| ChatGPT draft | Problem | Change | Check |
|---|---|---|---|
| Read airline rows after skipping the first line | A wrong header or an incomplete file could pass when old carrier rows existed | Validate the header, names and all 16 codes before writing | Six invalid airline files leave the database unchanged |
| Compare totals after loading the same extract twice | An update can rewrite rows without changing the totals | Check the connection’s change count on replay | 336,792 inserts on the first load, zero writes on the second |
| Check that the dashboard contains 36 datasets | Counting alone cannot confirm which airport and month each key represents | Compare the complete key set with the three airports and twelve months | All 36 keys and 144 filtered tables match the expected results |

## Size

16 carriers and 336,776 departures took 13,783,040 bytes including the index. The first import took 2,027 ms and the repeat took 1,362 ms. Of 328,521 measured departures, 72,914 were late. The 8,255 unknowns remain visible. A historical frequency cannot establish the best staffing level today.
