PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS airline(
 code TEXT PRIMARY KEY CHECK(length(code)=2), name TEXT NOT NULL
) STRICT;
CREATE TABLE IF NOT EXISTS departure(
 source_row INTEGER PRIMARY KEY CHECK(source_row>0),
 month INTEGER NOT NULL CHECK(month BETWEEN 1 AND 12),
 origin TEXT NOT NULL CHECK(origin IN ('JFK','EWR','LGA')),
 carrier TEXT NOT NULL REFERENCES airline(code),
 hour INTEGER NOT NULL CHECK(hour BETWEEN 0 AND 23),
 delay INTEGER,
 late INTEGER GENERATED ALWAYS AS (delay>=15) STORED
) STRICT;
CREATE INDEX IF NOT EXISTS ix_shift ON departure(origin,month,hour,late);
