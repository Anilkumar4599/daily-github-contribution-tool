import csv
from pathlib import Path
from datetime import date
from collections import Counter

folder = Path(__file__).parent
csv_file = folder / "defect_sample_data.csv"

required_columns = [
    "Defect_ID", "QC_Date", "Project", "Kit_ID",
    "Item_Category", "Defect_Severity", "Defect_Status",
    "Defect_Owner", "Root_Cause_Category",
    "Retest_Due_Date", "Closure_Date"
]

required_values = [
    "Defect_ID", "QC_Date", "Project", "Kit_ID",
    "Item_Category", "Defect_Severity", "Defect_Status",
    "Defect_Owner", "Root_Cause_Category"
]

valid_severity = {"Critical", "High", "Medium", "Low"}

valid_status = {
    "Open", "In Progress", "Retest Pending", "Closed"
}

valid_root_causes = {
    "Component Failure",
    "Manufacturing Defect",
    "QC Process",
    "Supplier Quality",
    "Assembly Error",
    "Installation Damage"
}

def parse_date(value):
    if not value:
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None

with csv_file.open("r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    columns = reader.fieldnames or []
    rows = list(reader)

missing_columns = [
    column for column in required_columns if column not in columns
]

if missing_columns:
    print("VALIDATION FAILED")
    print("Missing columns:", ", ".join(missing_columns))
    raise SystemExit(1)

checks = []

def add_check(description, passed):
    checks.append((description, bool(passed)))

add_check("Sample contains 8 defect records", len(rows) == 8)

add_check(
    "Required fields are populated",
    all(
        row[field].strip()
        for row in rows
        for field in required_values
    )
)

defect_ids = [row["Defect_ID"] for row in rows]

add_check(
    "Defect IDs are unique",
    len(defect_ids) == len(set(defect_ids))
)

add_check(
    "Severity values are valid",
    all(row["Defect_Severity"] in valid_severity for row in rows)
)

add_check(
    "Status values are valid",
    all(row["Defect_Status"] in valid_status for row in rows)
)

add_check(
    "Root cause categories are valid",
    all(row["Root_Cause_Category"] in valid_root_causes for row in rows)
)

qc_dates = [parse_date(row["QC_Date"]) for row in rows]

add_check(
    "QC dates use valid YYYY-MM-DD format",
    all(value is not None for value in qc_dates)
)

retest_dates_valid = True
closure_dates_valid = True
closure_rules_valid = True

for row in rows:
    qc_date = parse_date(row["QC_Date"])
    retest_date = parse_date(row["Retest_Due_Date"])
    closure_date = parse_date(row["Closure_Date"])

    if retest_date and (not qc_date or retest_date < qc_date):
        retest_dates_valid = False

    if closure_date and (not qc_date or closure_date < qc_date):
        closure_dates_valid = False

    if row["Defect_Status"] == "Closed" and not closure_date:
        closure_rules_valid = False

    if row["Defect_Status"] != "Closed" and closure_date:
        closure_rules_valid = False

add_check(
    "Retest due dates are valid and not before QC dates",
    retest_dates_valid
)

add_check(
    "Closure dates are valid and not before QC dates",
    closure_dates_valid
)

add_check(
    "Closure dates match defect status",
    closure_rules_valid
)

failed = sum(not passed for _, passed in checks)

print("\nDAY 157 - DEFECT DATA VALIDATION")
print("-" * 45)

for description, passed in checks:
    print(f"{'PASS' if passed else 'FAIL'}: {description}")

print("\nVALIDATION SUMMARY")
print(f"Total checks: {len(checks)}")
print(f"Passed: {len(checks) - failed}")
print(f"Failed: {failed}")

if failed:
    print("\nOVERALL VALIDATION: FAILED")
    raise SystemExit(1)

status_counts = Counter(row["Defect_Status"] for row in rows)
severity_counts = Counter(row["Defect_Severity"] for row in rows)

total = len(rows)
closed = status_counts["Closed"]
unresolved = total - closed
critical_high_unresolved = sum(
    1 for row in rows
    if row["Defect_Severity"] in {"Critical", "High"}
    and row["Defect_Status"] != "Closed"
)

print("\nVERIFIED DEFECT SUMMARY")
print(f"Total defects: {total}")
print(f"Closed defects: {closed}")
print(f"Unresolved defects: {unresolved}")
print(f"Critical/High unresolved: {critical_high_unresolved}")
print(f"Closure rate: {closed / total * 100:.2f}%")

print("\nSTATUS BREAKDOWN")
for status, count in sorted(status_counts.items()):
    print(f"{status}: {count}")

print("\nSEVERITY BREAKDOWN")
for severity, count in sorted(severity_counts.items()):
    print(f"{severity}: {count}")

print("\nOVERALL VALIDATION: PASSED")
