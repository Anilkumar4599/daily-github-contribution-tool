import csv
from pathlib import Path

folder = Path(__file__).parent
csv_file = folder / "management_dashboard_sample.csv"

required_columns = [
    "ReportMonth", "Project", "ProcurementValueINR",
    "KitsPlanned", "KitsShipped", "QCTested",
    "QCPassed", "QCFailed", "POsRaised", "POsOnTime"
]

numeric_columns = [
    "ProcurementValueINR", "KitsPlanned", "KitsShipped",
    "QCTested", "QCPassed", "QCFailed",
    "POsRaised", "POsOnTime"
]

with csv_file.open("r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    columns = reader.fieldnames or []
    rows = list(reader)

checks = []

def check(description, condition):
    checks.append((description, bool(condition)))

check("Required columns are present",
      all(column in columns for column in required_columns))

if not all(column in columns for column in required_columns):
    print("Validation stopped: required columns are missing.")
    raise SystemExit(1)

check("Exactly four project records", len(rows) == 4)

projects = [row["Project"] for row in rows]
check("Project names are unique",
      len(projects) == len(set(projects)))

try:
    for row in rows:
        for column in numeric_columns:
            row[column] = int(row[column])

    check("All numeric values are non-negative",
          all(row[column] >= 0 for row in rows
              for column in numeric_columns))

    check("Shipped kits do not exceed planned kits",
          all(row["KitsShipped"] <= row["KitsPlanned"]
              for row in rows))

    check("QC tested equals passed plus failed",
          all(row["QCTested"] ==
              row["QCPassed"] + row["QCFailed"]
              for row in rows))

    check("POs on time do not exceed POs raised",
          all(row["POsOnTime"] <= row["POsRaised"]
              for row in rows))

    totals = {
        column: sum(row[column] for row in rows)
        for column in numeric_columns
    }

    check("Procurement total is Rs. 11,50,000",
          totals["ProcurementValueINR"] == 1150000)
    check("Planned kits total is 330",
          totals["KitsPlanned"] == 330)
    check("Shipped kits total is 300",
          totals["KitsShipped"] == 300)
    check("QC tested total is 314",
          totals["QCTested"] == 314)
    check("QC passed total is 300",
          totals["QCPassed"] == 300)
    check("QC failed total is 14",
          totals["QCFailed"] == 14)
    check("POs raised total is 23",
          totals["POsRaised"] == 23)
    check("POs on time total is 19",
          totals["POsOnTime"] == 19)

except ValueError:
    check("All numeric values are valid integers", False)

print("\nDAY 156 – MANAGEMENT DASHBOARD VALIDATION")
print("-" * 48)

for description, passed in checks:
    print(f"{'PASS' if passed else 'FAIL'}: {description}")

failed = sum(not passed for _, passed in checks)

print("\nVALIDATION SUMMARY")
print(f"Total checks: {len(checks)}")
print(f"Passed: {len(checks) - failed}")
print(f"Failed: {failed}")

if failed:
    raise SystemExit(1)

pending = totals["KitsPlanned"] - totals["KitsShipped"]
shipment_rate = totals["KitsShipped"] / totals["KitsPlanned"] * 100
qc_rate = totals["QCPassed"] / totals["QCTested"] * 100
po_rate = totals["POsOnTime"] / totals["POsRaised"] * 100

print("\nVERIFIED MANAGEMENT KPIs")
print(f"Pending kits: {pending}")
print(f"Shipment achievement: {shipment_rate:.2f}%")
print(f"QC pass rate: {qc_rate:.2f}%")
print(f"PO on-time rate: {po_rate:.2f}%")
print("\nOVERALL VALIDATION: PASSED")
