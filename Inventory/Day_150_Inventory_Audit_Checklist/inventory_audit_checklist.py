import csv
from pathlib import Path

CSV_FILE = Path(__file__).with_name("inventory_audit_checklist.csv")

REQUIRED_COLUMNS = [
    "audit_id",
    "category",
    "audit_check",
    "system_qty",
    "physical_qty",
    "status",
    "evidence",
    "remarks",
]

VALID_STATUSES = {"Completed", "Pending"}


def main():
    if not CSV_FILE.exists():
        print("ERROR: Inventory audit CSV file not found.")
        return 1

    with CSV_FILE.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        missing_columns = [
            column
            for column in REQUIRED_COLUMNS
            if column not in (reader.fieldnames or [])
        ]

        if missing_columns:
            print("ERROR: Missing columns:", ", ".join(missing_columns))
            return 1

        rows = list(reader)

    if not rows:
        print("ERROR: No audit records found.")
        return 1

    errors = []

    for row_number, row in enumerate(rows, start=2):
        if not row["audit_id"].strip():
            errors.append(f"Row {row_number}: Audit ID is missing.")

        if row["status"].strip() not in VALID_STATUSES:
            errors.append(f"Row {row_number}: Invalid audit status.")

        for column in ("system_qty", "physical_qty"):
            try:
                quantity = int(row[column])
                if quantity < 0:
                    errors.append(
                        f"Row {row_number}: {column} cannot be negative."
                    )
            except ValueError:
                errors.append(
                    f"Row {row_number}: {column} must be a whole number."
                )

    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print("-", error)
        return 1

    completed = sum(
        row["status"].strip() == "Completed" for row in rows
    )
    pending = sum(
        row["status"].strip() == "Pending" for row in rows
    )

    discrepancies = [
        row
        for row in rows
        if int(row["system_qty"]) != int(row["physical_qty"])
    ]

    print("\n=== INVENTORY AUDIT CHECKLIST SUMMARY ===")
    print(f"Total audit checks       : {len(rows)}")
    print(f"Completed checks         : {completed}")
    print(f"Pending checks           : {pending}")
    print(f"Quantity discrepancies   : {len(discrepancies)}")

    if discrepancies:
        print("\n=== STOCK QUANTITY DISCREPANCIES ===")

        for row in discrepancies:
            system_qty = int(row["system_qty"])
            physical_qty = int(row["physical_qty"])
            variance = physical_qty - system_qty

            print(
                f"{row['audit_id']} | {row['category']} | "
                f"System: {system_qty} | Physical: {physical_qty} | "
                f"Variance: {variance}"
            )
    else:
        print("\nNo stock quantity discrepancies found.")

    print("\nValidation: PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
