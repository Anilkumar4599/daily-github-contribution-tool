# Day 153 – QC Dashboard Data Dictionary

## 1. Objective

Create a data dictionary for a Quality Control dashboard using practical QC inspection fields.

## 2. Project Files

- qc_dashboard_data_dictionary.csv
- qc_dashboard_test_cases.csv
- validate_qc_dictionary.py
- README.md

## 3. Data Dictionary

The dictionary describes 17 QC fields including:

- QC inspection reference
- Inspection date
- Project and kit information
- Item category
- Inspection result
- Defect count and description
- Defect severity
- Defect ownership
- Root cause category
- QC engineer
- Retest and closure dates
- Defect status
- Remarks

## 4. Business Assumptions

1. Each record represents one kit inspection.
2. QC record IDs must be unique.
3. Inspection results are Pass, Fail, Rework or Pending.
4. Defect severity is Critical, High, Medium, Low or Not Applicable.
5. Defect ownership is HW, SW, EDGE, Other or Not Applicable.
6. Not Applicable is used when a defect-related field does not apply.
7. Date values follow YYYY-MM-DD format.
8. Retest and closure dates may be blank when not applicable.
9. The primary defect is recorded for each inspection.
10. Multiple defect details can be managed in a separate detail table in a future version.

## 5. Test Cases

Six test cases are included:

- TC-01: Valid QC record ID.
- TC-02: Valid Critical severity.
- TC-03: Invalid severity.
- TC-04: Valid inspection result.
- TC-05: Invalid inspection result.
- TC-06: Missing QC record ID.

## 6. Validation

Run:

python -m py_compile validate_qc_dictionary.py

python validate_qc_dictionary.py

The validation program checks dictionary structure and executes all six test cases.

## 7. Intended Power BI Dashboard Use

The dictionary can support:

- Daily QC inspection volume.
- First-pass yield.
- Defect severity distribution.
- HW/SW/EDGE ownership analysis.
- Project-wise defect analysis.
- Open versus closed defects.
- Retest and closure monitoring.

## 8. Learning Outcome

Understand how a data dictionary standardizes QC information before importing it into Power BI.
