import csv
import re
import sys
from pathlib import Path

CSV_FILE = Path(__file__).with_name("procurement_kpi_catalog.csv")

REQUIRED_COLUMNS = [
    "KPI_ID",
    "KPI_Name",
    "Category",
    "Definition",
    "Calculation",
    "Unit",
    "Required_Data"
]

ALLOWED_CATEGORIES = {
    "Cost",
    "Volume",
    "Delivery",
    "Inventory",
    "Quality",
    "Process",
    "Finance"
}


def validate_kpis():
    if not CSV_FILE.exists():
        print("ERROR: KPI CSV file not found.")
        return False

    with CSV_FILE.open(
        mode="r",
        newline="",
        encoding="utf-8-sig"
    ) as file:
        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            print("ERROR: CSV file is empty.")
            return False

        missing_columns = [
            column for column in REQUIRED_COLUMNS
            if column not in reader.fieldnames
        ]

        if missing_columns:
            print("ERROR: Missing columns:", missing_columns)
            return False

        rows = list(reader)

    errors = []
    seen_ids = set()
    seen_names = set()

    if len(rows) != 10:
        errors.append(
            f"Expected 10 KPI records but found {len(rows)}."
        )

    for row_number, row in enumerate(rows, start=2):
        for column in REQUIRED_COLUMNS:
            value = row.get(column)

            if value is None or not value.strip():
                errors.append(
                    f"Row {row_number}: {column} cannot be blank."
                )

        kpi_id = (row.get("KPI_ID") or "").strip()
        kpi_name = (row.get("KPI_Name") or "").strip()
        category = (row.get("Category") or "").strip()

        if kpi_id and not re.fullmatch(r"KPI-\d{2}", kpi_id):
            errors.append(
                f"Row {row_number}: Invalid KPI ID {kpi_id}."
            )

        if kpi_id in seen_ids:
            errors.append(
                f"Row {row_number}: Duplicate KPI ID {kpi_id}."
            )
        seen_ids.add(kpi_id)

        if kpi_name.lower() in seen_names and kpi_name:
            errors.append(
                f"Row {row_number}: Duplicate KPI name {kpi_name}."
            )
        seen_names.add(kpi_name.lower())

        if category and category not in ALLOWED_CATEGORIES:
            errors.append(
                f"Row {row_number}: Invalid category {category}."
            )

    if errors:
        print("\n=== KPI VALIDATION FAILED ===")
        for error in errors:
            print("-", error)
        return False

    print("\n=== PROCUREMENT KPI VALIDATION ===")
    print("Total KPI records :", len(rows))
    print("Unique KPI IDs    :", len(seen_ids))
    print("Unique KPI names  :", len(seen_names))
    print("Required fields   : PASSED")
    print("Category checks   : PASSED")
    print("Duplicate checks  : PASSED")
    print("KPI ID checks     : PASSED")
    print("\nOverall Validation: PASSED")

    return True


if __name__ == "__main__":
    sys.exit(0 if validate_kpis() else 1)
