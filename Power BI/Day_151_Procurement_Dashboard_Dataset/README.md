# Day 151 – Procurement Dashboard Sample Dataset

## 1. Project Objective

Create a sample procurement dataset for developing a Power BI procurement dashboard.

The dataset covers purchase orders, suppliers, projects, material quantities, procurement costs, delivery status and invoice status.

## 2. Dataset Details

- Dataset: procurement_dashboard_sample.csv
- Reporting period: November 2026
- Total sample records: 12
- Suppliers: PRAMA, Oasis, Texecom and Aditya Infotech
- Projects: Project Alpha, Project Beta and Project Gamma
- Currency: Indian Rupees (INR)

## 3. Dataset Columns

| Column | Description |
|---|---|
| PO_Number | Purchase order reference |
| PO_Date | Date of purchase order |
| Project | Project associated with the PO |
| Vendor | Supplier name |
| Item_Category | Material category |
| Item_Description | Material description |
| Qty_Ordered | Quantity ordered |
| Qty_Received | Quantity received |
| Unit_Cost_INR | Unit price excluding GST |
| GST_Rate_Percent | GST percentage |
| Expected_Delivery_Date | Supplier commitment date |
| Actual_Receipt_Date | Actual material receipt date |
| PO_Status | Received, Partially Received or Pending |
| Invoice_Status | Paid, Pending or Not Received |

## 4. Assumptions

1. All records are fictional sample data created for learning.
2. Each row represents one purchase order and one material line.
3. Each PO number is unique in this sample dataset.
4. All prices are in Indian Rupees.
5. Unit cost excludes GST.
6. GST is assumed to be 18% for all sample records.
7. Pending quantity is calculated as Qty_Ordered minus Qty_Received.
8. Actual receipt date is blank when no material has been received.
9. Partially Received means received quantity is greater than zero but less than ordered quantity.
10. Pending means no material has been received.
11. Cancelled purchase orders are excluded from this sample.

## 5. Suggested Dashboard KPIs

- Total Purchase Orders
- Total Procurement Value
- Total Ordered Quantity
- Total Received Quantity
- Pending Material Quantity
- Supplier-wise Procurement Value
- Project-wise Procurement Spend
- PO Delivery Status
- Invoice Payment Status

## 6. Reference Totals for Validation

- Total PO records: 12
- Total ordered quantity: 280 units
- Total received quantity: 243 units
- Total pending quantity: 37 units
- Total basic procurement value: Rs. 900,300
- GST amount: Rs. 162,054
- Total procurement value including GST: Rs. 1,062,354

These reference totals are based on the sample data and should be used to validate the Power BI report.

## 7. Intended Power BI Visuals

1. KPI cards for total POs and procurement value.
2. Bar chart for supplier-wise procurement value.
3. Column chart for project-wise spend.
4. Donut chart for PO status distribution.
5. Table for pending material and supplier follow-up.
6. Chart for invoice status distribution.

## 8. Learning Outcome

Understand how procurement transaction data is structured and prepared before importing it into Power BI.
