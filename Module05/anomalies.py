from pathlib import Path
import sqlite3

d = sqlite3.connect(":memory:")
d.executescript(Path(__file__).with_name("small.sql").read_text(encoding="utf8"))
print(
    "site rows changed",
    d.execute("update flat5 set site='Bielefeld' where machine_id='cnc-01'").rowcount,
)
d.execute("insert into flat5(part_no,part_price) values('P-9999',10)")
print("unused part", d.execute("select * from flat5 where part_no='P-9999'").fetchone())
d.execute("delete from flat5 where job_id in (1,2)")
print(
    "P-0001 facts left",
    d.execute("select count(*) from flat5 where part_no='P-0001'").fetchone(),
)
