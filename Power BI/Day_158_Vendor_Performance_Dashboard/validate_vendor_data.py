import csv
from datetime import datetime
from pathlib import Path

DATA_FILE = Path(__file__).with_name("vendor_po_sample_data.csv")

REQUIRED_COLUMNS = [
    "PO_ID",
    "Vendor",
    "PO_Date",
    "Promised_Date",
    "Actual_Receipt_Date",
    "Item_Category",
    "Qty_Ordered",
    "Qty_Received",
    "Defective_Qty",
    "PO_Value",
    "Delivery_Status",
]

ALLOWED_STATUSES = {"On Time", "Late", "Pending"}


def parse_date(value):
    return datetime.strptime(value, "%Y-%m-%d").date()


def load_data():
    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def status_matches_dates(row):
    status = row["Delivery_Status"]
    actual = row["Actual_Receipt_Date"]

    if status == "Pending":
        return actual == "" and int(row["Qty_Received"]) == 0

    if not actual:
        return False

    actual_date = parse_date(actual)
    promised_date = parse_date(row["Promised_Date"])

    if status == "On Time":
        return actual_date <= promised_date

    if status == "Late":
        return actual_date > promised_date

    return False


def main():
    rows = load_data()

    checks = []

    checks.append((
        "Exactly 8 sample PO records",
        len(rows) == 8
    ))

    checks.append((
        "All required columns are present",
        bool(rows) and set(REQUIRED_COLUMNS).issubset(rows[0].keys())
    ))

    checks.append((
        "PO IDs are unique",
        len({row["PO_ID"] for row in rows}) == len(rows)
    ))

    checks.append((
        "Required fields are populated",
        all(
            row[column].strip()
            for row in rows
            for column in REQUIRED_COLUMNS
            if column != "Actual_Receipt_Date"
        )
    ))

    checks.append((
        "Delivery statuses are valid",
        all(row["Delivery_Status"] in ALLOWED_STATUSES for row in rows)
    ))

    checks.append((
        "Dates have valid YYYY-MM-DD format",
        all(
            parse_date(row[column])
            for row in rows
            for column in ["PO_Date", "Promised_Date"]
            + (["Actual_Receipt_Date"] if row["Actual_Receipt_Date"] else [])
        )
    ))

    checks.append((
        "PO date is not after promised date",
        all(
            parse_date(row["PO_Date"]) <= parse_date(row["Promised_Date"])
            for row in rows
        )
    ))

    checks.append((
        "Received quantity is between zero and ordered quantity",
        all(
            0 <= int(row["Qty_Received"]) <= int(row["Qty_Ordered"])
            for row in rows
        )
    ))

    checks.append((
        "Defective quantity is between zero and received quantity",
        all(
            0 <= int(row["Defective_Qty"]) <= int(row["Qty_Received"])
            for row in rows
        )
    ))

    checks.append((
        "PO values are positive",
        all(float(row["PO_Value"]) > 0 for row in rows)
    ))

    checks.append((
        "Delivery status matches receipt and promised dates",
        all(status_matches_dates(row) for row in rows)
    ))

    checks.append((
        "Actual receipt date is not before PO date",
        all(
            not row["Actual_Receipt_Date"]
            or parse_date(row["Actual_Receipt_Date"]) >= parse_date(row["PO_Date"])
            for row in rows
        )
    ))

    checks.append((
        "Pending POs have no receipt date and zero received quantity",
        all(
            row["Delivery_Status"] != "Pending"
            or (
                row["Actual_Receipt_Date"] == ""
                and int(row["Qty_Received"]) == 0
            )
            for row in rows
        )
    ))

    passed = sum(result for _, result in checks)
    failed = len(checks) - passed

    print("\n=== VENDOR DATA VALIDATION ===")

    for name, result in checks:
        print(f"[{'PASS' if result else 'FAIL'}] {name}")

    print(f"\nTotal checks: {len(checks)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")

    print("\n=== FOUR REQUIRED TEST CASES ===")

    test_cases = [
        (
            "TC-01: Unique PO IDs",
            len({row["PO_ID"] for row in rows}) == len(rows)
        ),
        (
            "TC-02: Received quantity does not exceed ordered quantity",
            all(
                int(row["Qty_Received"]) <= int(row["Qty_Ordered"])
                for row in rows
            )
        ),
        (
            "TC-03: Defective quantity does not exceed received quantity",
            all(
                int(row["Defective_Qty"]) <= int(row["Qty_Received"])
                for row in rows
            )
        ),
        (
            "TC-04: Delivery status agrees with receipt dates",
            all(status_matches_dates(row) for row in rows)
        ),
    ]

    test_passed = sum(result for _, result in test_cases)

    for name, result in test_cases:
        print(f"[{'PASS' if result else 'FAIL'}] {name}")

    print(f"\nTest cases passed: {test_passed}/{len(test_cases)}")

    total_pos = len(rows)
    total_value = sum(float(row["PO_Value"]) for row in rows)
    ordered_qty = sum(int(row["Qty_Ordered"]) for row in rows)
    received_qty = sum(int(row["Qty_Received"]) for row in rows)
    defective_qty = sum(int(row["Defective_Qty"]) for row in rows)

    received_pos = [
        row for row in rows if row["Actual_Receipt_Date"]
    ]

    on_time_pos = [
        row for row in received_pos
        if parse_date(row["Actual_Receipt_Date"])
        <= parse_date(row["Promised_Date"])
    ]

    pending_material_pos = [
        row for row in rows
        if int(row["Qty_Received"]) < int(row["Qty_Ordered"])
    ]

    on_time_rate = len(on_time_pos) / len(received_pos) * 100
    receipt_rate = received_qty / ordered_qty * 100
    defect_rate = defective_qty / received_qty * 100

    print("\n=== MANAGEMENT KPI SUMMARY ===")
    print(f"Total POs: {total_pos}")
    print(f"Total PO Value: Rs. {total_value:,.0f}")
    print(f"Total Ordered Qty: {ordered_qty}")
    print(f"Total Received Qty: {received_qty}")
    print(f"Pending Quantity: {ordered_qty - received_qty}")
    print(f"On-Time POs: {len(on_time_pos)}")
    print(f"POs with Receipt Dates: {len(received_pos)}")
    print(f"On-Time Delivery: {on_time_rate:.2f}%")
    print(f"Receipt Completion: {receipt_rate:.2f}%")
    print(f"Defective Quantity: {defective_qty}")
    print(f"Defect Rate: {defect_rate:.2f}%")
    print(f"Pending Material POs: {len(pending_material_pos)}")

    if failed or test_passed != len(test_cases):
        raise SystemExit("\nVALIDATION FAILED. Please review the errors.")

    print("\nSUCCESS: All validation checks and test cases passed.")


if __name__ == "__main__":
    main()
