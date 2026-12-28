from pathlib import Path
import sqlite3

original = Path(__file__).with_name("corrected-schema.sql").read_text(encoding="utf8")
reconstruction = """
pragma foreign_keys=on;
create table machine(machine_id integer primary key,serial_no text unique,site text,installed text);
create table technician(technician_id integer primary key,name text);
create table part(part_no text primary key not null,description text,unit_price numeric);
create table maint_job(job_id integer primary key,machine_id integer not null references machine,technician_id integer not null references technician,done_on text);
create table job_part(job_id integer not null references maint_job,part_no text not null references part,primary key(job_id,part_no));
"""


def inspect(schema):
    d = sqlite3.connect(":memory:")
    d.executescript(schema)
    d.executescript("""
    insert into machine values (1,'SN-1','GT','2020-01-01'),(2,'SN-2','BI','2021-01-01');
    insert into technician values(1,'Jo'),(2,'Sam');
    insert into part values('P-1','Pin',1),('P-2','Nut',2);
    insert into maint_job values(1,1,1,'2026-01-01'),(2,1,1,'2026-01-02');
    insert into job_part values(1,'P-1'),(1,'P-2'),(2,'P-1');
    """)
    links = []
    for child in ("maint_job", "job_part"):
        for _, _, parent, key, *rest in d.execute(
            "pragma foreign_key_list(" + child + ")"
        ):
            counts = list(
                d.execute(
                    f"SELECT p.{key},count(c.{key}) FROM {parent} p LEFT JOIN {child} c USING({key}) GROUP BY p.{key} ORDER BY 1"
                )
            )
            links.append((parent, child, key, counts))
    assert not d.execute("pragma foreign_key_check").fetchall()
    print(sorted(links))
    try:
        d.execute("insert into part values('P-3','Bolt',-1)")
    except sqlite3.IntegrityError:
        print("negative price rejected")
    else:
        print("negative price accepted")
    return sorted(links)


assert inspect(original) == inspect(reconstruction)
