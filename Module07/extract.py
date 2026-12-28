"""Optional. Regenerate the compact extract from nycflights13==0.0.3 data files."""

from importlib.metadata import distribution
from pathlib import Path
import csv, zipfile, io, gzip, shutil

base = Path(__file__).resolve().parent
package = distribution("nycflights13")
assert package.version == "0.0.3"
src = package.locate_file("nycflights13/data")
shutil.copyfile(src / "airlines.csv", base / "airlines.csv")
fields = "month origin carrier hour dep_delay".split()
with (
    zipfile.ZipFile(src / "flights.csv.zip") as z,
    z.open("flights.csv") as raw,
    gzip.open(base / "departures.csv.gz", "wt", encoding="utf8", newline="") as out,
):
    writer = csv.writer(out)
    writer.writerow(fields)
    for row in csv.DictReader(io.TextIOWrapper(raw, encoding="utf8")):
        writer.writerow([row[k] for k in fields])
