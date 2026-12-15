# Day 152 – Procurement Dashboard KPIs

## 1. Objective

Document 10 useful procurement KPIs for a Power BI procurement dashboard.

## 2. KPI Categories

- Cost: Procurement spend, average PO value and cost savings.
- Volume: Total purchase orders.
- Delivery: On-time delivery percentage.
- Inventory: Material receipt and pending quantity.
- Quality: Supplier defect rate.
- Process: PO approval cycle time.
- Finance: Invoice payment cycle time.

## 3. Important Calculation Assumptions

1. Procurement spend excludes GST.
2. Cancelled POs are excluded from spend and PO counts.
3. Average PO value uses unique non-cancelled PO numbers.
4. On-time delivery is measured on completed deliveries only.
5. Pending material quantity is ordered quantity minus received quantity, with a minimum of zero.
6. Supplier defect rate uses received quantity as its denominator.
7. Approval cycle time uses approved requests with valid request and approval dates.
8. Invoice payment cycle time uses invoices with both invoice and payment dates.
9. Cost savings compares actual spend against an agreed baseline for comparable items.
10. Cost savings can be negative when actual spend exceeds baseline spend.

## 4. Input Validation

The Python validation program checks:

- Required CSV columns.
- Exactly 10 KPI records.
- Unique KPI IDs.
- Unique KPI names.
- Non-empty mandatory fields.
- Valid KPI ID format.
- Valid KPI categories.

## 5. Project Files

- procurement_kpi_catalog.csv
- validate_procurement_kpis.py
- README.md

## 6. Learning Outcome

Understand procurement KPI definitions, calculations and the importance of data validation before importing information into Power BI.
