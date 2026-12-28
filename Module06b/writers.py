"""Run standalone for SQLite. Add --pg with pgserver and psycopg installed for local PostgreSQL."""

import sqlite3, sys, tempfile
from pathlib import Path

schema = "CREATE TABLE machine(machine_id INTEGER PRIMARY KEY,site TEXT NOT NULL,parts_produced INTEGER NOT NULL DEFAULT 0)"
step = "UPDATE machine SET parts_produced=parts_produced+1 WHERE machine_id=1"
read = "SELECT parts_produced FROM machine WHERE machine_id=1"


def probe(a, b, error):
    a.execute(schema)
    a.execute("insert into machine values(1,'GT',0),(2,'BI',0)")
    a.commit()
    a.execute(step)
    print("second session sees", b.execute(read).fetchone())
    try:
        b.execute(step)
    except error as e:
        print("blocked", str(e).splitlines()[0])
    else:
        raise AssertionError()
    b.rollback()
    a.commit()
    b.execute(step)
    b.commit()
    assert a.execute(read).fetchone() == (2,)
    print("two committed increments", a.execute(read).fetchone())
    a.commit()
    old = a.execute(read).fetchone()[0]
    b.execute(step)
    b.commit()
    marker = "?" if isinstance(a, sqlite3.Connection) else "%s"
    a.execute(
        f"update machine set parts_produced={marker} where machine_id=1", (old + 1,)
    )
    a.commit()
    print(
        "stale replacement",
        old,
        "+ two intended increments ->",
        b.execute(read).fetchone(),
    )
    assert b.execute(read).fetchone() == (3,)
    a.close()
    b.close()


with tempfile.TemporaryDirectory() as tmp:
    file = Path(tmp) / "lab.db"
    print("SQLite")
    probe(
        sqlite3.connect(file),
        sqlite3.connect(file, timeout=0.1),
        sqlite3.OperationalError,
    )
if "--pg" in sys.argv:
    import pgserver, psycopg

    root = Path(tempfile.mkdtemp())
    pg = pgserver.get_server(root, cleanup_mode="delete")
    uri = pg.get_uri()
    print("PostgreSQL local")
    b = psycopg.connect(uri)
    b.execute("set lock_timeout='150ms'")
    b.commit()
    probe(psycopg.connect(uri), b, psycopg.errors.LockNotAvailable)
    pg.cleanup()
    try:
        psycopg.connect(uri, connect_timeout=2)
    except psycopg.OperationalError:
        print("service stopped, connection failed")
