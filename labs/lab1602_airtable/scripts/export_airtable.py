import csv
import json
import os
import urllib.parse
import urllib.request
from pathlib import Path


API_KEY = os.environ["AIRTABLE_API_KEY"]
BASE_ID = os.environ["AIRTABLE_BASE_ID"]
TABLES = [table.strip() for table in os.getenv("AIRTABLE_TABLES", "").split(",") if table.strip()]
OUTPUT_DIR = Path(os.getenv("OUTPUT_DIR", "/app/output"))
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def fetch_table(table_name: str) -> list[dict]:
    records: list[dict] = []
    offset = None
    while True:
        query = {}
        if offset:
            query["offset"] = offset
        url = (
            f"https://api.airtable.com/v0/{BASE_ID}/{urllib.parse.quote(table_name)}"
            f"?{urllib.parse.urlencode(query)}"
        )
        request = urllib.request.Request(url, headers={"Authorization": f"Bearer {API_KEY}"})
        with urllib.request.urlopen(request, timeout=30) as response:
            payload = json.loads(response.read().decode("utf-8"))
        records.extend(payload.get("records", []))
        offset = payload.get("offset")
        if not offset:
            return records


for table in TABLES:
    rows = [record.get("fields", {}) for record in fetch_table(table)]
    output = OUTPUT_DIR / f"{table}.csv"
    fieldnames = sorted({key for row in rows for key in row.keys()})
    with output.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Exported {len(rows)} rows from {table} to {output}")

