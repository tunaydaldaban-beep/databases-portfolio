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


def expect_rejection(base, con, reason, previous):
    with (
        patch.object(ingest, "BASE", base),
        patch.object(ingest, "DB", base / "shifts.db"),
    ):
        try:
            ingest.build()
        except ValueError as error:
            assert reason in str(error), error
        else:
            raise AssertionError("Invalid input replaced a good snapshot")
    assert con.execute("SELECT * FROM departure").fetchall() == [
        (1, 7, "EWR", "UA", 17, 5, 0)
    ]
    assert con.execute("SELECT * FROM airline ORDER BY code").fetchall() == previous


def check_rollback():
    with tempfile.TemporaryDirectory() as folder:
        base = Path(folder)
        (base / "schema.sql").write_bytes((ingest.BASE / "schema.sql").read_bytes())
        airlines = base / "airlines.csv"
        original = (
            (ingest.BASE / "airlines.csv").read_text(encoding="utf8").splitlines()
        )
        with closing(sqlite3.connect(base / "shifts.db")) as con:
            con.executescript((base / "schema.sql").read_text(encoding="utf8"))
            previous = [
                (code, "Previous " + code) for code in sorted(ingest.CARRIER_CODES)
            ]
            con.executemany("INSERT INTO airline VALUES (?, ?)", previous)
            con.execute("INSERT INTO departure VALUES (1,7,'EWR','UA',17,5)")
            con.commit()
            airlines.write_text("\n".join(original), encoding="utf8")
            for last, reason in [(None, "Incomplete snapshot"), ("bad", "Rejected")]:
                with gzip.open(base / "departures.csv.gz", "wt", newline="") as f:
                    rows = csv.writer(f)
                    rows.writerow(["month", "origin", "carrier", "hour", "dep_delay"])
                    rows.writerow([7, "EWR", "UA", 17, 90])
                    if last:
                        rows.writerow([7, "EWR", "UA", 17, last])
                expect_rejection(base, con, reason, previous)

            # A complete old lookup table must never hide a broken input file.
            for lines, reason in [
                (["code,name", *original[1:]], "airline header"),
                (original[:-1], "16 airline codes"),
                (original[:-1] + [original[1]], "16 airline codes"),
                (original[:-1] + ["ZZ,Extra"], "16 airline codes"),
                (original[:-1] + ["YV,  "], "Invalid airline row"),
                (original[:-1] + ["YV"], "Invalid airline row"),
            ]:
                airlines.write_text("\n".join(lines), encoding="utf8")
                expect_rejection(base, con, reason, previous)
    print(
        "Two invalid flight batches and six invalid airline files preserved the previous snapshot."
    )


def check_html():
    html = (ingest.BASE / "ShiftScope.html").read_text(encoding="utf8")
    assert "\u0130" not in html and "text-transform" not in html
    data = json.JSONDecoder().raw_decode(html.split("const data=", 1)[1])[0]
    assert set(data) == {
        f"{o}-{m}" for o in ("EWR", "JFK", "LGA") for m in range(1, 13)
    }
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
