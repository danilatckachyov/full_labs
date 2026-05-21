import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def count_csv_rows(path: Path) -> int:
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        return sum(1 for _ in csv.DictReader(file))


schema = read_json(ROOT / "airtable_schema.json")
webhook = read_json(ROOT / "integration" / "webhook_config.json")

assert len(schema["tables"]) == 4, "Expected 4 Airtable tables"
assert webhook["action"]["type"] == "webhook", "Expected webhook action"

expected_csv = {
    "customers.csv": 3,
    "products.csv": 6,
    "orders.csv": 3,
    "order_items.csv": 6,
}

for filename, min_rows in expected_csv.items():
    rows = count_csv_rows(ROOT / "exported_data" / filename)
    assert rows >= min_rows, f"{filename} must contain at least {min_rows} rows"

print("Airtable artifacts are valid.")

