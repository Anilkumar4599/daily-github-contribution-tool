
from pathlib import Path
import csv

CSV_FILE = Path(__file__).with_name("inventory_kpi_sample.csv")

REQUIRED_COLUMNS = [
    "item_code",
    "item_name",
    "opening_stock",
    "stock_received",
    "stock_issued",
    "closing_stock",
    "minimum_stock",
    "unit_cost"
]


def format_indian_number(number):
    """Format numbers using Indian comma grouping."""
    value = str(int(number))

    if len(value) <= 3:
        return value

    last_three = value[-3:]
    remaining = value[:-3]
    groups = []

    while remaining:
        groups.insert(0, remaining[-2:])
        remaining = remaining[:-2]

    return ",".join(groups + [last_three])


def read_inventory_data():
    if not CSV_FILE.exists():
        raise ValueError("Inventory CSV file was not found.")

    inventory = []
    seen_codes = set()

    with open(CSV_FILE, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            raise ValueError("CSV file has no header.")

        missing_columns = [
            column for column in REQUIRED_COLUMNS
            if column not in reader.fieldnames
        ]

        if missing_columns:
            raise ValueError(f"Missing columns: {missing_columns}")

        for row_number, row in enumerate(reader, start=2):
            item_code = (row.get("item_code") or "").strip()
            item_name = (row.get("item_name") or "").strip()

            if not item_code or not item_name:
                raise ValueError(
                    f"Missing item code or item name at row {row_number}."
                )

            if item_code in seen_codes:
                raise ValueError(f"Duplicate item code: {item_code}")

            seen_codes.add(item_code)

            record = {
                "item_code": item_code,
                "item_name": item_name
            }

            numeric_columns = [
                "opening_stock",
                "stock_received",
                "stock_issued",
                "closing_stock",
                "minimum_stock",
                "unit_cost"
            ]

            for column in numeric_columns:
                value = (row.get(column) or "").strip()

                try:
                    number = int(value)
                except ValueError:
                    raise ValueError(
                        f"Invalid {column} at row {row_number}."
                    )

                if number < 0:
                    raise ValueError(
                        f"Negative {column} at row {row_number}."
                    )

                record[column] = number

            expected_closing = (
                record["opening_stock"]
                + record["stock_received"]
                - record["stock_issued"]
            )

            if expected_closing < 0:
                raise ValueError(
                    f"Insufficient stock at row {row_number}."
                )

            if expected_closing != record["closing_stock"]:
                raise ValueError(
                    f"Stock mismatch for {item_code}. "
                    f"Expected {expected_closing}, "
                    f"found {record['closing_stock']}."
                )

            inventory.append(record)

    if not inventory:
        raise ValueError("No inventory records found in CSV.")

    return inventory


def generate_report(inventory):
    total_skus = len(inventory)

    opening_stock = sum(
        item["opening_stock"] for item in inventory
    )

    stock_received = sum(
        item["stock_received"] for item in inventory
    )

    stock_issued = sum(
        item["stock_issued"] for item in inventory
    )

    closing_stock = sum(
        item["closing_stock"] for item in inventory
    )

    closing_stock_value = sum(
        item["closing_stock"] * item["unit_cost"]
        for item in inventory
    )

    low_stock_items = [
        item for item in inventory
        if item["closing_stock"] <= item["minimum_stock"]
    ]

    print("\n========================================")
    print("     MONTHLY INVENTORY KPI REPORT")
    print("========================================")
    print("Reporting Period : November 2026")
    print("----------------------------------------")

    print(f"Total SKUs       : {total_skus}")
    print(f"Opening Stock    : {opening_stock} units")
    print(f"Stock Received   : {stock_received} units")
    print(f"Stock Issued     : {stock_issued} units")
    print(f"Closing Stock    : {closing_stock} units")

    print(
        "Closing Stock Value : Rs. "
        + format_indian_number(closing_stock_value)
    )

    print(f"Low Stock Items  : {len(low_stock_items)}")

    print("\n========================================")
    print("          ITEM-WISE SUMMARY")
    print("========================================")

    for item in inventory:
        status = (
            "LOW STOCK"
            if item["closing_stock"] <= item["minimum_stock"]
            else "OK"
        )

        item_value = item["closing_stock"] * item["unit_cost"]

        print(f"\nItem Code : {item['item_code']}")
        print(f"Item Name : {item['item_name']}")
        print(f"Closing Stock : {item['closing_stock']}")
        print(f"Minimum Stock : {item['minimum_stock']}")
        print(f"Status : {status}")
        print(
            "Stock Value : Rs. "
            + format_indian_number(item_value)
        )

    print("\n========================================")
    print("           REPORT COMPLETED")
    print("========================================")


def main():
    try:
        inventory = read_inventory_data()
        generate_report(inventory)

    except (OSError, ValueError) as error:
        print(f"\nERROR: {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
