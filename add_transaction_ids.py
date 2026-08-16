"""Add deterministic same-day customer transaction IDs to the bundled sample data."""
from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path


path = Path(__file__).parent / "demo_data" / "supermarket_mvp_sample_30_skus_3_months.csv"
with path.open(newline="") as source:
    rows = list(csv.DictReader(source))
    fields = list(rows[0])

if "Transaction_ID" not in fields:
    fields.insert(2, "Transaction_ID")

by_date: dict[str, list[dict[str, str]]] = defaultdict(list)
for row in rows:
    by_date[row["Date"]].append(row)

for day, day_rows in by_date.items():
    # Six product records per synthetic customer basket. Pasta and sauce share
    # a basket deliberately, giving the demo a genuine cross-sell signal.
    for index, row in enumerate(day_rows):
        basket = index // 6 + 1
        row["Transaction_ID"] = f"TXN-{day.replace('-', '')}-{basket:03d}"

with path.open("w", newline="") as target:
    writer = csv.DictWriter(target, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
