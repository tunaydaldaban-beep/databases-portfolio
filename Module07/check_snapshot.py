"""Check the refusal path on disposable data and compare the rendered snapshot with SQL."""

import csv
import gzip
import json
import sqlite3
import tempfile
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

import ingest


def check_rollback():
    with tempfile.TemporaryDirectory() as folder:
        base = Path(folder)
        for name in ("airlines.csv", "schema.sql"):
            (base / name).write_bytes((ingest.BASE / name).read_bytes())
        db = base / "shifts.db"
        with closing(sqlite3.connect(db)) as con:
            con.executescript((base / "schema.sql").read_text(encoding="utf-8"))
            con.execute("INSERT INTO airline VALUES ('UA','United')")
            con.execute("INSERT INTO departure VALUES (1,7,'EWR','UA',17,5)")
            con.commit()
            for last, reason in [(None, "Incomplete snapshot"), ("bad", "Rejected")]:
                with gzip.open(base / "departures.csv.gz", "wt", newline="") as f:
                    rows = csv.writer(f)
                    rows.writerow(["month", "origin", "carrier", "hour", "dep_delay"])
                    rows.writerow([7, "EWR", "UA", 17, 90])
                    if last:
                        rows.writerow([7, "EWR", "UA", 17, last])
                with patch.object(ingest, "BASE", base), patch.object(ingest, "DB", db):
                    try:
                        ingest.build()
                    except ValueError as error:
                        assert reason in str(error)
                    else:
                        raise AssertionError("Invalid input replaced a good snapshot")
                assert con.execute("SELECT delay FROM departure").fetchall() == [(5,)]
                assert con.execute("SELECT * FROM airline").fetchall() == [
                    ("UA", "United")
                ]
    print("Truncated and malformed input both preserved the previous snapshot.")


def check_html():
    html = (ingest.BASE / "ShiftScope.html").read_text(encoding="utf8")
    assert "\u0130" not in html and "text-transform" not in html
    data = json.JSONDecoder().raw_decode(html.split("const data=", 1)[1])[0]
    assert len(data) == 36
    with closing(sqlite3.connect(ingest.DB.as_uri() + "?mode=ro", uri=True)) as db:
        for key, rows in data.items():
            airport, month = key.split("-")
            for floor in (1, 100, 500, 1000):
                expected = db.execute(
                    ingest.QUERY, (airport, int(month), floor)
                ).fetchall()
                assert [tuple(r) for r in rows if r[2] >= floor] == expected
    print("All 144 filter combinations in the offline snapshot match SQL.")


if __name__ == "__main__":
    check_rollback()
    check_html()
