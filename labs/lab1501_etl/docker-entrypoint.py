import os
import subprocess
import sys


def run(command: list[str]) -> int:
    print("+", " ".join(command), flush=True)
    return subprocess.call(command)


mode = os.getenv("LAB_MODE", "run").lower()

if mode == "test":
    sys.exit(run(["pytest", "tests", "-q", "-p", "no:cacheprovider"]))

sys.path.insert(0, "/app/src")
from etl_pipeline import SalesETLPipeline

pipeline = SalesETLPipeline(
    csv_path=os.getenv("CSV_PATH", "/app/data/sales.csv"),
    db_path=os.getenv("DB_PATH", "/app/output/sales.db"),
    report_dir=os.getenv("REPORT_DIR", "/app/output/report"),
)
pipeline.run()

