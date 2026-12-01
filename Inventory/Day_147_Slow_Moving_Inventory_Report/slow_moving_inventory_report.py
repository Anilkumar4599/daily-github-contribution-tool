
import csv
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path


BASE_DIR = Path(__file__).parent
CSV_FILE = BASE_DIR / "slow_moving_inventory.csv"

REQUIRED_COLUMNS = [
    "item_code",
    "item_name",
    "current_stock",
    "unit_cost",
    "last_issue_date",
]


def format_inr(amount):
    """Format an amount using Indian number grouping."""
    amount = f"{amount:.2f}"
    whole, decimal = amount.split(".")
    if len(whole) > 3:
        last_three = whole[-3:]
        remaining = whole[:-3]
        groups = []

        while remaining:
            groups.insert(0, remaining[-2:])
            remaining = remaining[:-2]

        whole = ",".join(groups) + "," + last_three

    return f"Rs. {whole}.{decimal}"


def load_inventory():
    """Read and validate inventory records."""
    if not CSV_FILE.exists():
        raise FileNotFoundError(f"CSV file not found: {CSV_FILE}")

    inventory = []
    seen_codes = set()
    report_date = date.today()

    with CSV_FILE.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("CSV file is empty or has no header.")

        missing_columns = [
            column for column in REQUIRED_COLUMNS
            if column not in reader.fieldnames
        ]

        if missing_columns:
            raise ValueError(
                f"Missing required columns: {missing_columns}"
            )

        for row_number, row in enumerate(reader, start=2):

            if not any(value and value.strip() for value in row.values()):
                continue

            item_code = (row.get("item_code") or "").strip()
            item_name = (row.get("item_name") or "").strip()

            if not item_code or not item_name:
                raise ValueError(
                    f"Row {row_number}: Item code and item name are required."
                )

            if item_code.upper() in seen_codes:
                raise ValueError(
                    f"Row {row_number}: Duplicate item code {item_code}."
                )

            seen_codes.add(item_code.upper())

            stock_text = (row.get("current_stock") or "").strip()

            if not stock_text.isdigit():
                raise ValueError(
                    f"Row {row_number}: Current stock must be a "
                    "non-negative whole number."
                )

            current_stock = int(stock_text)

            try:
                unit_cost = Decimal(
                    (row.get("unit_cost") or "").strip()
                )
            except InvalidOperation:
                raise ValueError(
                    f"Row {row_number}: Invalid unit cost."
                )

            if not unit_cost.is_finite() or unit_cost < 0:
                raise ValueError(
                    f"Row {row_number}: Unit cost cannot be negative "
                    "or non-finite."
                )

            issue_text = (row.get("last_issue_date") or "").strip()

            if issue_text:
                try:
                    last_issue_date = datetime.strptime(
                        issue_text, "%Y-%m-%d"
                    ).date()
                except ValueError:
                    raise ValueError(
                        f"Row {row_number}: Invalid issue date. "
                        "Use YYYY-MM-DD."
                    )

                if last_issue_date > report_date:
                    raise ValueError(
                        f"Row {row_number}: Last issue date cannot "
                        "be in the future."
                    )

                days_since_issue = (
                    report_date - last_issue_date
                ).days

                if days_since_issue <= 30:
                    classification = "Active"
                    action = "Monitor usage"
                elif days_since_issue <= 90:
                    classification = "Watch"
                    action = "Review movement"
                else:
                    classification = "Slow Moving"
                    action = "Review/redeploy stock"

            else:
                last_issue_date = None
                days_since_issue = None
                classification = "Never Issued"
                action = "Check usage and demand"

            stock_value = Decimal(current_stock) * unit_cost

            inventory.append({
                "item_code": item_code,
                "item_name": item_name,
                "current_stock": current_stock,
                "unit_cost": unit_cost,
                "last_issue_date": last_issue_date,
                "days_since_issue": days_since_issue,
                "classification": classification,
                "action": action,
                "stock_value": stock_value,
            })

    if not inventory:
        raise ValueError("No inventory records found in the CSV.")

    return inventory, report_date


def generate_report(inventory, report_date):
    """Calculate and display inventory movement KPIs."""
    total_items = len(inventory)
    total_quantity = sum(item["current_stock"] for item in inventory)

    total_value = sum(
        (item["stock_value"] for item in inventory),
        Decimal("0")
    )

    slow_items = [
        item for item in inventory
        if item["classification"] == "Slow Moving"
    ]

    never_issued_items = [
        item for item in inventory
        if item["classification"] == "Never Issued"
    ]

    slow_value = sum(
        (item["stock_value"] for item in slow_items),
        Decimal("0")
    )

    never_issued_value = sum(
        (item["stock_value"] for item in never_issued_items),
        Decimal("0")
    )

    print("\n" + "=" * 95)
    print("             SLOW-MOVING INVENTORY REPORT")
    print("=" * 95)

    print(f"Report Date              : {report_date.strftime('%d-%b-%Y')}")
    print(f"Total Inventory Items    : {total_items}")
    print(f"Total Stock Quantity     : {total_quantity:,} units")
    print(f"Total Inventory Value    : {format_inr(total_value)}")
    print(f"Slow-Moving Items        : {len(slow_items)}")
    print(f"Slow-Moving Stock Value  : {format_inr(slow_value)}")
    print(f"Never-Issued Items       : {len(never_issued_items)}")
    print(f"Never-Issued Stock Value : {format_inr(never_issued_value)}")

    print("\nITEM-WISE INVENTORY ANALYSIS")
    print("-" * 95)

    print(
        f"{'Item Name':25} | {'Days':>5} | {'Stock':>5} | "
        f"{'Stock Value':>15} | {'Classification'}"
    )
    print("-" * 95)

    for item in inventory:
        days = (
            str(item["days_since_issue"])
            if item["days_since_issue"] is not None
            else "N/A"
        )

        print(
            f"{item['item_name'][:25]:25} | "
            f"{days:>5} | "
            f"{item['current_stock']:>5} | "
            f"{format_inr(item['stock_value']):>15} | "
            f"{item['classification']}"
        )

    print("-" * 95)
    print("\nMANAGEMENT ACTIONS")

    for item in inventory:
        if item["classification"] in ("Slow Moving", "Never Issued"):
            print(
                f"- {item['item_name']}: {item['action']} "
                f"({format_inr(item['stock_value'])})"
            )

    print("\nReport generated successfully.")


def main():
    try:
        inventory, report_date = load_inventory()
        generate_report(inventory, report_date)

    except (FileNotFoundError, ValueError) as error:
        print(f"\nVALIDATION ERROR: {error}")


if __name__ == "__main__":
    main()
