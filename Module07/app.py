"""Render every airport/month via bound SQL into a portable offline dashboard."""

from ingest import BASE, DB, QUERY
import json, sqlite3, webbrowser, sys
from contextlib import closing

if not DB.exists():
    raise SystemExit("Run ingest.py first.")
with closing(sqlite3.connect(DB.as_uri() + "?mode=ro", uri=True)) as db:
    data = {
        f"{o}-{m}": db.execute(QUERY, (o, m, 1)).fetchall()
        for o in ("EWR", "JFK", "LGA")
        for m in range(1, 13)
    }
out = BASE / "ShiftScope.html"
out.write_text(
    (BASE / "view.html")
    .read_text(encoding="utf8")
    .replace("DATA_HERE", json.dumps(data)),
    encoding="utf8",
)
print(out.name, "ready")
if "--open" in sys.argv:
    webbrowser.open(out.as_uri())
