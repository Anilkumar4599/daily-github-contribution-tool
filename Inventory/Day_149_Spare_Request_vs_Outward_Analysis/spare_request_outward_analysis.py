
import csv
from collections import defaultdict
from datetime import datetime
from pathlib import Path


BASE_DIR = Path(__file__).parent
CSV_FILE = BASE_DIR / "spare_request_outward.csv"

REQUIRED_COLUMNS = [
    "request_id",
    "request_date",
    "project",
    "item_code",
    "item_name",
    "requested_qty",
    "outward_qty",
]


def load_records():
    """Read and validate spare request records."""

    if not CSV_FILE.exists():
        raise FileNotFoundError(f"CSV file not found: {CSV_FILE}")

    records = []
    seen_ids = set()

    with CSV_FILE.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("CSV file is empty or has no header.")

        missing = [
            column for column in REQUIRED_COLUMNS
            if column not in reader.fieldnames
        ]

        if missing:
            raise ValueError(f"Missing required columns: {missing}")

        for row_number, row in enumerate(reader, start=2):

            if not any(value and value.strip() for value in row.values()):
                continue

            request_id = (row.get("request_id") or "").strip()
            project = (row.get("project") or "").strip()
            item_code = (row.get("item_code") or "").strip()
            item_name = (row.get("item_name") or "").strip()

            if not all([request_id, project, item_code, item_name]):
                raise ValueError(
                    f"Row {row_number}: Required details cannot be blank."
                )

            if request_id in seen_ids:
                raise ValueError(
                    f"Row {row_number}: Duplicate request ID {request_id}."
                )

            seen_ids.add(request_id)

            try:
                request_date = datetime.strptime(
                    row["request_date"].strip(), "%Y-%m-%d"
                ).date()
            except (ValueError, AttributeError):
                raise ValueError(
                    f"Row {row_number}: Invalid request date. "
                    "Use YYYY-MM-DD."
                )

            quantities = {}

            for field in ("requested_qty", "outward_qty"):
                value = (row.get(field) or "").strip()

                if not value.isdigit():
                    raise ValueError(
                        f"Row {row_number}: {field} must be a "
                        "non-negative whole number."
                    )

                quantities[field] = int(value)

            requested = quantities["requested_qty"]
            outward = quantities["outward_qty"]

            if requested <= 0:
                raise ValueError(
                    f"Row {row_number}: Requested quantity must be greater than zero."
                )

            if outward > requested:
                raise ValueError(
                    f"Row {row_number}: Outward quantity cannot exceed "
                    "requested quantity."
                )

            records.append({
                "request_id": request_id,
                "request_date": request_date,
                "project": project,
                "item_code": item_code,
                "item_name": item_name,
                "requested_qty": requested,
                "outward_qty": outward,
                "pending_qty": requested - outward,
            })

    if not records:
        raise ValueError("No spare request records found.")

    return records


def generate_report(records):
    """Calculate overall, item-wise and project-wise analysis."""

    total_requests = len(records)
    total_requested = sum(r["requested_qty"] for r in records)
    total_outward = sum(r["outward_qty"] for r in records)
    total_pending = total_requested - total_outward

    fulfilment = (total_outward / total_requested) * 100

    item_summary = defaultdict(
        lambda: {
            "requested": 0,
            "outward": 0,
            "pending": 0,
        }
    )

    project_summary = defaultdict(
        lambda: {
            "requested": 0,
            "outward": 0,
            "pending": 0,
        }
    )

    for record in records:
        item = item_summary[record["item_name"]]
        project = project_summary[record["project"]]

        for summary in (item, project):
            summary["requested"] += record["requested_qty"]
            summary["outward"] += record["outward_qty"]
            summary["pending"] += record["pending_qty"]

    print("\n" + "=" * 85)
    print("          SPARE REQUEST VS OUTWARD ANALYSIS")
    print("=" * 85)

    print(f"Total Spare Requests      : {total_requests}")
    print(f"Total Requested Quantity  : {total_requested} units")
    print(f"Total Outward Quantity    : {total_outward} units")
    print(f"Total Pending Quantity    : {total_pending} units")
    print(f"Fulfilment Percentage     : {fulfilment:.2f}%")

    print("\nITEM-WISE ANALYSIS")
    print("-" * 85)
    print(
        f"{'Item Name':25} | {'Requested':>9} | "
        f"{'Outward':>7} | {'Pending':>7}"
    )
    print("-" * 85)

    for item_name, data in item_summary.items():
        print(
            f"{item_name[:25]:25} | "
            f"{data['requested']:>9} | "
            f"{data['outward']:>7} | "
            f"{data['pending']:>7}"
        )

    print("\nPROJECT-WISE ANALYSIS")
    print("-" * 85)
    print(
        f"{'Project':25} | {'Requested':>9} | "
        f"{'Outward':>7} | {'Pending':>7}"
    )
    print("-" * 85)

    for project, data in project_summary.items():
        print(
            f"{project[:25]:25} | "
            f"{data['requested']:>9} | "
            f"{data['outward']:>7} | "
            f"{data['pending']:>7}"
        )

    print("\nPENDING SPARE REQUESTS")

    for record in records:
        if record["pending_qty"] > 0:
            print(
                f"- {record['request_id']} | "
                f"{record['item_name']} | "
                f"Pending: {record['pending_qty']} units | "
                f"Project: {record['project']}"
            )

    print("\nReport generated successfully.")


def main():
    try:
        records = load_records()
        generate_report(records)

    except (FileNotFoundError, ValueError) as error:
        print(f"\nVALIDATION ERROR: {error}")


if __name__ == "__main__":
    main()
