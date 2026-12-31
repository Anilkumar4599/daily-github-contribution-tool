# Day 158 – Vendor Performance Dashboard

## Objective
Design a Power BI dashboard to monitor supplier delivery, receipt completion, purchase order value and quality performance.

## Project Files
1. vendor_po_sample_data.csv
2. vendor_dashboard_specification.md
3. validate_vendor_data.py
4. README.md

## Run Validation
From the repository root, run:

python "Power BI/Day_158_Vendor_Performance_Dashboard/validate_vendor_data.py"

## Expected Sample Results
- Total POs: 8
- Total PO Value: Rs. 14,15,000
- Ordered Quantity: 500
- Received Quantity: 423
- Pending Quantity: 77
- On-Time POs: 4
- On-Time Delivery: 57.14%
- Receipt Completion: 84.60%
- Defective Quantity: 18
- Defect Rate: 4.26%
- Pending Material POs: 3

## Required Test Cases
- TC-01: Check unique PO IDs.
- TC-02: Received quantity must not exceed ordered quantity.
- TC-03: Defective quantity must not exceed received quantity.
- TC-04: Delivery status must match promised and actual receipt dates.

## Validation
The Python script performs 13 data checks and four test cases.

## Important Note
All sample records are fictional and intended for learning and dashboard design.
Supplier risk thresholds are proposed demonstration criteria, not approved company policy.
