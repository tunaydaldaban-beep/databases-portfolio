# ShiftScope · Verification record

[Raw run](run.txt) · [Test code](../verify.py) · [Query](../queries.sql)

## Index

Filter Newark in July with at least 100 observed delays per hour. The same 336,776-row in-memory copy, warm-up and nine fully fetched executions produced identical sorted results.

| Stage | SQLite plan | Median |
|---|---|---:|
| Before | SCAN departure, temp trees for grouping and ordering | 19.395 ms |
| After | SEARCH departure USING INDEX ix_shift (origin=? AND month=?), temp tree for ordering | 1.059 ms |

The index groups matching hours together. The final ordering still depends on aggregate counts. These are warm local timings. A separate CSV recount matched all 36 airport/month combinations. Newark 17:00 had 368 delayed of 745 known, with 28 missing out of 773 scheduled.

## Injection

An isolated two-row label table compared `"SELECT name FROM label WHERE name='"+value+"'"` to `execute("SELECT name FROM label WHERE name=?", (value,))`. A fixed test string containing a quote and a true condition returned A and B in the naive case and no rows with binding. The application uses only bound filter values. The browser receives numeric aggregates.

## Integrity

A missing carrier reference failed the FK. Hour 24 failed CHECK. Non-numeric and short rows were reported by source position. The production loader rolls back an invalid batch. The test fixture retained 14, 15 and NULL minutes, yielding 0, 1 and NULL. This gives one late flight out of two observed, or 50%. Missing observations cannot be assumed punctual or cancelled.

[Snapshot tests](../check_snapshot.py) use a disposable database. One input ends early and another contains a malformed delay. In both cases the earlier delay and airline record survived the transaction. The same script compares all 144 dashboard filter combinations to SQL after generation.

## AI verification log

AI assistance covered implementation, tests and documentation. The checks below document design alternatives evaluated during development.

| Draft idea | Failure risk | Revision | Evidence |
|---|---|---|---|
| Divide late departures by all scheduled flights | Unknown delays depress the rate | Divide by COUNT(late) | Three-row fixture gives 50% instead of 33.3% |
| Compare only the first result after indexing | Lower ranks could silently change | Compare every row and independently recount | 36 airport/month checks |
| Use a source row number as a permanent flight ID | Reordering the file changes identity | Limit it to the pinned snapshot and reject incomplete input | Replaying the same extract changed zero rows. Reordered releases require a rebuild. |

## Size

16 carriers and 336,776 departures took 13,783,040 bytes including the index. First import 1,951 ms, repeat 1,474 ms. Of 328,521 measured departures, 72,914 were late. The 8,255 unknowns remain visible. A historical frequency cannot establish the best staffing level today.
