import csv, sqlite3, sys
from contextlib import closing
from pathlib import Path
from time import perf_counter

base = Path(__file__).resolve().parent


def read(name):
    return (base / name).read_text(encoding="utf8")


def ingest(db, path):
    with path.open(encoding="utf-8-sig", newline="") as file, db:
        reader = csv.DictReader(file)
        db.executemany(
            read("upsert.sql"),
            ((r["sensor_id"], r["ts"], r["value"], r["interval_s"]) for r in reader),
        )


def reject(db, q):
    try:
        db.execute(q)
    except sqlite3.DatabaseError as exc:
        print(q.strip().splitlines()[-1], "=>", exc)
        return
    raise AssertionError(q)


def check_corrections():
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript(read("schema.sql"))
        db.executemany(
            "INSERT INTO sensor VALUES (?,?,?,?)",
            [(1, "cnc", "temp_c", "degC"), (2, "cnc", "vib_rms", "mm/s")],
        )
        upsert = read("upsert.sql")
        ts = "2026-03-01 10:00:00"
        values = [(2.0, 1), (2.0, 3), (2.7, 3), (2.7, 3), (2.9, 3), (1.4, 3), (2.1, 3)]
        db.executemany(upsert, [(2, ts, v, seconds) for v, seconds in values])
        assert db.execute("SELECT value, interval_s FROM reading").fetchall() == [
            (2.1, 3)
        ]
        changes = db.execute(
            "SELECT old_value, new_value FROM audit ORDER BY audit_id"
        ).fetchall()
        assert changes == [(2.0, 2.7), (2.7, 2.9), (2.9, 1.4), (1.4, 2.1)]
        db.executemany(upsert, [(1, ts, 1.0, 1), (1, ts, 3.0, 1)])
        alarms = db.execute(
            "SELECT sensor_id, value FROM alarm ORDER BY alarm_id"
        ).fetchall()
        assert alarms == [(2, 2.7), (2, 2.1)]
        print("vibration corrections", changes, "alarms", alarms)


def demo():
    check_corrections()
    path = base / "edge.db"
    if path.exists():
        path.chmod(0o600)
    db = sqlite3.connect(path)
    db.executescript(read("schema.sql"))
    db.executescript(
        "CREATE TEMP TABLE loose(id INTEGER,metric TEXT,v REAL); INSERT INTO loose VALUES (1,'temp_c',9000),(1,'temp_c','hot'),(2,'bogus',-500);"
    )
    print("loose", db.execute("select * from loose").fetchall())
    db.execute(
        "CREATE TEMP TABLE tight(id INTEGER PRIMARY KEY,metric TEXT CHECK(metric in ('temp_c','vib_rms')),v REAL CHECK(v between -273.15 and 5000)) STRICT"
    )
    for row in ["1,'temp_c',9000", "1,'temp_c','hot'", "2,'bogus',-500"]:
        reject(db, "INSERT INTO tight VALUES(" + row + ")")
    for i, q in enumerate(read("examples.sql").split(";")):
        if q.strip():
            if i < 2:
                db.execute(q)
            else:
                reject(db, q)
    reject(db, "INSERT INTO reading(sensor_id,ts,value,interval_s) VALUES(1,'x',1,0)")
    reject(db, "INSERT INTO sensor VALUES(3,'cnc-03','temp_c',NULL)")
    for i in range(2):
        ingest(db, base / "readings.csv")
        counts = [
            db.execute("select count(*) from " + t).fetchone()[0]
            for t in ("reading", "alarm", "audit")
        ]
        print("pass", i + 1, "readings alarms audits", counts)
        assert counts == [3, 1, 1]
    print(
        "generated",
        db.execute("select value,interval_s,energy_j from reading").fetchall(),
    )
    db.execute("update reading set value=1.4 where sensor_id=2 and value>2")
    db.commit()
    for t in ("alarm", "audit", "public_readings", "machine_health"):
        print(t, db.execute("select * from " + t).fetchall())
    db.close()
    ro = sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)
    reject(ro, "delete from reading")
    ro.close()
    try:
        path.chmod(0o444)
        ro = sqlite3.connect(path)
        print("mode", oct(path.stat().st_mode & 0o777))
        try:
            ro.execute("delete from reading")
        except sqlite3.Error as e:
            print("OS protection", e)
        else:
            print("privileged writer bypassed mode bits")
        ro.rollback()
        ro.close()
    finally:
        path.chmod(0o600)
    rows = [(2, str(i), 2.1, 1) for i in range(10000)]
    for timing in ("off", "AFTER", "BEFORE"):
        db = sqlite3.connect(":memory:")
        db.executescript(
            read("schema.sql").replace(
                "AFTER INSERT",
                timing + " INSERT" if timing != "off" else "AFTER INSERT",
            )
        )
        if timing == "off":
            db.execute("drop trigger trg_vib_alarm")
        db.execute("insert into sensor values(2,'cnc','vib_rms','mm/s')")
        start = perf_counter()
        db.executemany(read("upsert.sql"), rows)
        db.commit()
        print(timing, "10k ms", round((perf_counter() - start) * 1000, 2))
        db.execute(read("upsert.sql"), rows[0])
        n = db.execute("select count(*) from alarm").fetchone()[0]
        print("after replay alarms", n)
        assert n == {"off": 0, "AFTER": 10000, "BEFORE": 10001}[timing]
        db.close()


if __name__ == "__main__":
    if len(sys.argv) == 1:
        demo()
    else:
        db = sqlite3.connect(base / "edge.db")
        db.execute("pragma foreign_keys=on")
        ingest(db, Path(sys.argv[1]))
        db.close()
