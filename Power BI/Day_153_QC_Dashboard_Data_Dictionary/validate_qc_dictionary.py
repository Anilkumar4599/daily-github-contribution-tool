import csv
import re
import sys
from pathlib import Path

BASE_DIR = Path(__file__).parent

DICTIONARY_FILE = BASE_DIR / "qc_dashboard_data_dictionary.csv"
TEST_FILE = BASE_DIR / "qc_dashboard_test_cases.csv"

REQUIRED_COLUMNS = [
    "Field_Name",
    "Data_Type",
    "Description",
    "Business_Use",
    "Allowed_Values",
    "Validation_Rule",
    "Example_Value"
]

ALLOWED_TYPES = {
    "Text",
    "Date",
    "Whole Number",
    "Category"
}

FIELD_RULES = {
    "QC_Record_ID": lambda value: bool(
        re.fullmatch(r"QC-\d{3}", value)
    ),
    "Defect_Severity": lambda value: value in {
        "Critical", "High", "Medium", "Low", "Not Applicable"
    },
    "Inspection_Result": lambda value: value in {
        "Pass", "Fail", "Rework", "Pending"
    },
    "Defect_Status": lambda value: value in {
        "Open", "In Progress", "Closed", "Not Applicable"
    },
    "Defect_Owner": lambda value: value in {
        "HW", "SW", "EDGE", "Other", "Not Applicable"
    }
}


def read_csv(file_path):
    with file_path.open(
        "r", newline="", encoding="utf-8-sig"
    ) as file:
        return list(csv.DictReader(file))


def validate_dictionary():
    if not DICTIONARY_FILE.exists():
        print("ERROR: Data dictionary file not found.")
        return None

    with DICTIONARY_FILE.open(
        "r", newline="", encoding="utf-8-sig"
    ) as file:
        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            print("ERROR: Data dictionary is empty.")
            return None

        missing = [
            column for column in REQUIRED_COLUMNS
            if column not in reader.fieldnames
        ]

        if missing:
            print("ERROR: Missing columns:", missing)
            return None

        rows = list(reader)

    errors = []
    field_names = set()

    if len(rows) < 15:
        errors.append("At least 15 dictionary fields are required.")

    for row_number, row in enumerate(rows, start=2):
        for column in REQUIRED_COLUMNS:
            if not (row.get(column) or "").strip():
                errors.append(
                    f"Row {row_number}: {column} cannot be blank."
                )

        name = (row.get("Field_Name") or "").strip()
        data_type = (row.get("Data_Type") or "").strip()

        if name in field_names:
            errors.append(
                f"Row {row_number}: Duplicate field {name}."
            )

        field_names.add(name)

        if data_type and data_type not in ALLOWED_TYPES:
            errors.append(
                f"Row {row_number}: Invalid data type {data_type}."
            )

    return rows, errors


def validate_test_cases(dictionary_fields):
    if not TEST_FILE.exists():
        print("ERROR: Test case file not found.")
        return False

    rows = read_csv(TEST_FILE)

    required = {
        "Test_Case_ID",
        "Field_Name",
        "Input_Value",
        "Expected_Result",
        "Scenario"
    }

    if not rows:
        print("ERROR: No test cases found.")
        return False

    if not required.issubset(rows[0].keys()):
        print("ERROR: Test case columns are missing.")
        return False

    if len(rows) < 3:
        print("ERROR: At least three test cases are required.")
        return False

    test_ids = set()
    passed = 0
    failed = 0

    print("\n=== QC DASHBOARD TEST CASE RESULTS ===")

    for row in rows:
        test_id = row["Test_Case_ID"].strip()
        field_name = row["Field_Name"].strip()
        value = row["Input_Value"].strip()
        expected = row["Expected_Result"].strip()

        if test_id in test_ids:
            print(f"{test_id}: FAILED - Duplicate test ID")
            failed += 1
            continue

        test_ids.add(test_id)

        if field_name not in dictionary_fields:
            print(f"{test_id}: FAILED - Unknown field")
            failed += 1
            continue

        if value == "<BLANK>":
            value = ""

        rule = FIELD_RULES.get(field_name)

        if rule is None:
            print(f"{test_id}: FAILED - No validation rule defined")
            failed += 1
            continue

        actual = "VALID" if rule(value) else "INVALID"

        if actual == expected:
            print(f"{test_id}: PASSED - Expected {expected}")
            passed += 1
        else:
            print(
                f"{test_id}: FAILED - Expected {expected}, got {actual}"
            )
            failed += 1

    print("\nTest cases executed:", len(rows))
    print("Passed:", passed)
    print("Failed:", failed)

    return failed == 0


def main():
    result = validate_dictionary()

    if result is None:
        return 1

    rows, errors = result

    print("\n=== QC DATA DICTIONARY VALIDATION ===")
    print("Total dictionary fields:", len(rows))

    if errors:
        for error in errors:
            print("ERROR:", error)
        return 1

    print("Required columns: PASSED")
    print("Unique field names: PASSED")
    print("Data type validation: PASSED")

    dictionary_fields = {
        row["Field_Name"] for row in rows
    }

    tests_passed = validate_test_cases(dictionary_fields)

    if not tests_passed:
        print("\nOverall Validation: FAILED")
        return 1

    print("\nOverall Validation: PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
