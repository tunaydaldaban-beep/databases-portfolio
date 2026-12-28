# Three ways to load the same 172,800 readings

The shortest command was `sqlite-utils insert tour.db readings telemetry.csv --csv`. Version 4.4 detects types automatically and rejected the old --detect-types switch. The shell makes column types explicit, while Python's csv reader and bound inserts make the pipeline repeatable and easier to test. For a quick inspection use sqlite-utils, for a disposable join use the shell, and for a scheduled import use Python.

[Schema, rows and searches](tools.txt) came from sqlite-utils schema, rows --csv, enable-fts and search. Searching cnc initially returned no matches. Rebuilding the external-content FTS index with `INSERT INTO readings_fts(readings_fts) VALUES('rebuild')` fixed it. MATCH then counted 172,800 rows. The two displayed matches are a sample.

[Datasette](datasette.md) ran locally through its Python client. A separate [Datasette Lite](https://lite.datasette.io/) browser run remains unverified.
