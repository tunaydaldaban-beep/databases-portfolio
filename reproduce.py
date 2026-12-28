"""Run in a disposable copy, leaving saved measurements and databases untouched."""

import shutil, sys, tempfile, subprocess, os
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without -O so verification assertions are active.")
steps = {
    "module-01": ["generate_telemetry", "load_telemetry", "analyze"],
    "Module02": ["run_audit", "run_stretchers", "roundtrip"],
    "Module03": ["bench", "injection_demo"],
    "Module04": ["ingest"],
    "Module05": ["anomalies", "bench", "drop"],
    "Module06a": [
        "prepare",
        "to_parquet",
        "race",
        "plan",
        "boundary",
        "json_read",
        "stretch",
        "refresh --check",
        "refresh --check",
    ],
    "Module06b": ["json_bench", "kv_compare", "writers"],
    "Module07": ["verify", "app", "check_snapshot"],
}
base = Path(__file__).resolve().parent
import sqlite3, duckdb

print(
    "Python",
    sys.version.split()[0],
    "SQLite",
    sqlite3.sqlite_version,
    "DuckDB",
    duckdb.__version__,
)
with tempfile.TemporaryDirectory() as tmp:
    for module, scripts in steps.items():
        dst = Path(tmp) / module
        shutil.copytree(
            base / module,
            dst,
            ignore=shutil.ignore_patterns(
                "*.db*",
                "*.parquet",
                "__pycache__",
                "shelf_store*",
                "report_jobpart.csv",
            ),
        )
        for step in scripts:
            name, *args = step.split()
            print("Running", module, step, flush=True)
            subprocess.run(
                [sys.executable, str(dst / (name + ".py")), *args],
                check=True,
                cwd=tmp,
                env={**os.environ, "PYTHONUTF8": "1"},
            )
print(sum(map(len, steps.values())), "runs passed.")
