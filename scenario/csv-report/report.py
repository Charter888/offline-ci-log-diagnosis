"""Summarise a small CSV file for a reproducible Python project handoff."""

import argparse
import csv
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path

from report_format import format_amount


def summarise(config_path: Path) -> dict:
    config_path = config_path.resolve()
    config = json.loads(config_path.read_text(encoding="utf-8"))
    input_path = config_path.parent / config["input_path"]
    row_count = 0
    item_count = 0
    total = Decimal("0")
    with input_path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ["item", "quantity", "unit_price"]:
            raise ValueError("CSV header must be item,quantity,unit_price")
        for line_number, row in enumerate(reader, start=2):
            try:
                quantity = int(row["quantity"])
                unit_price = Decimal(row["unit_price"])
            except (ValueError, InvalidOperation, TypeError) as error:
                raise ValueError(f"Invalid number on CSV line {line_number}") from error
            if not row["item"] or quantity < 0 or not unit_price.is_finite() or unit_price < 0:
                raise ValueError(f"Invalid item or negative amount on CSV line {line_number}")
            row_count += 1
            item_count += quantity
            total += quantity * unit_price
    return {"rows": row_count, "items": item_count, "total": format_amount(total)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=Path(__file__).with_name("config.json"))
    args = parser.parse_args()
    print(json.dumps(summarise(args.config), sort_keys=True))


if __name__ == "__main__":
    main()
