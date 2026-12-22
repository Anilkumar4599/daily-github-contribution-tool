# Day 157 – Defect Dashboard Requirements

## Project Overview

This project defines a sample Power BI dashboard for monitoring
QC defects across projects, kits, item categories and defect owners.

## Project Files

- defect_sample_data.csv – Fictional sample defect records.
- defect_dashboard_requirements.md – Dashboard layout, KPIs,
  DAX measures, assumptions and management actions.
- validate_defect_data.py – Python input validation script.
- README.md – Project overview and instructions.

## Run Validation

From the repository root, execute:

python -m py_compile "Power BI/Day_157_Defect_Dashboard_Requirements/validate_defect_data.py"

python "Power BI/Day_157_Defect_Dashboard_Requirements/validate_defect_data.py"

## Sample Results

- Total defects: 8
- Closed defects: 3
- Unresolved defects: 5
- Critical/High unresolved: 4
- Closure rate: 37.50%

## Validation

The sample dataset passed all 10 validation checks.

## Important Note

All records are fictional and intended for learning and
Power BI dashboard design practice.
