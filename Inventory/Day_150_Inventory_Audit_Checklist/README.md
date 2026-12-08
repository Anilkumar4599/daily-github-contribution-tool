# Day 150 – Inventory Audit Checklist

## 1. Project Objective

Create a simple inventory audit checklist to verify stock accuracy, material movement, spare availability and inventory reconciliation.

The example is based on ATM E-Surveillance inventory operations.

## 2. Audit Areas

| No. | Audit Area | Verification |
|---|---|---|
| 1 | Physical Stock | Compare physical quantity with system quantity |
| 2 | Stock Inward | Verify received material against PO and GRN |
| 3 | Stock Outward | Verify issued material against approved records |
| 4 | Spare Inventory | Check spare availability and minimum stock |
| 5 | Damaged Stock | Identify and segregate damaged items |
| 6 | Pending Transactions | Check receipts and issues awaiting system entry |
| 7 | Stock Ageing | Identify slow-moving and obsolete inventory |
| 8 | Reconciliation | Review and approve stock differences |

## 3. Project Files

- inventory_audit_checklist.csv – Sample inventory audit records.
- inventory_audit_checklist.py – Validation and summary report.
- README.md – Project documentation.

## 4. How to Run

Run the following command:

python inventory_audit_checklist.py

## 5. Sample Results

- Total audit checks: 8
- Completed checks: 4
- Pending checks: 4
- Quantity discrepancies: 2

## 6. Calculation Logic

Variance = Physical Quantity - System Quantity

- Negative variance: Physical stock is lower than system stock.
- Positive variance: Physical stock is higher than system stock.
- Zero variance: Physical stock matches system stock.

## 7. Validation Rules

- Required CSV columns must be available.
- Audit ID must not be blank.
- Audit status must be Completed or Pending.
- System and physical quantities must be non-negative whole numbers.

## 8. Business Benefits

- Improves inventory accuracy.
- Identifies stock shortages.
- Supports spare inventory monitoring.
- Improves audit documentation.
- Helps management plan corrective actions.

## 9. Assumptions

This project uses fictional sample data for learning and demonstration.
It is not an actual company inventory audit.
