import os
import subprocess
import sys


def run(command: list[str]) -> int:
    print("+", " ".join(command), flush=True)
    return subprocess.call(command)


mode = os.getenv("LAB_MODE", "validate").lower()

if mode == "export":
    if not os.getenv("AIRTABLE_API_KEY") or not os.getenv("AIRTABLE_BASE_ID"):
        raise SystemExit("AIRTABLE_API_KEY and AIRTABLE_BASE_ID are required for LAB_MODE=export")
    sys.exit(run(["python", "scripts/export_airtable.py"]))

sys.exit(run(["python", "scripts/validate_artifacts.py"]))

