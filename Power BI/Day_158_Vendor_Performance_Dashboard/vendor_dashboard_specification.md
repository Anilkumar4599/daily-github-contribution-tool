# Vendor Performance Dashboard – Requirements Specification

## 1. Objective

Create a Power BI dashboard to monitor vendor performance across procurement, delivery, material receipt and quality.

The dashboard should help management identify reliable suppliers, suppliers requiring improvement and procurement risks.

## 2. Dashboard Audience

- CEO and Senior Management
- Head of Procurement
- Procurement Team
- Quality Control Team
- Inventory Team
- Accounts Team

## 3. Dashboard Filters

The dashboard should include:

- Vendor
- PO Date
- Item Category
- Delivery Status
- Project or Business Unit (future enhancement)

## 4. Management KPI Cards

| KPI | Definition |
|---|---|
| Total POs | Unique purchase orders |
| Total PO Value | Sum of PO values |
| On-Time Delivery % | On-time received POs / POs with receipt dates |
| Receipt Completion % | Total received quantity / Total ordered quantity |
| Defect Rate % | Defective quantity / Received quantity |
| Pending Material POs | POs where received quantity is less than ordered quantity |
| Pending Quantity | Ordered quantity less received quantity |

## 5. KPI Calculation Rules

1. Pending POs are excluded from the on-time delivery denominator.
2. A PO is on time when its actual receipt date is on or before its promised date.
3. Receipt completion is calculated using total quantities, not PO count.
4. Defect rate is calculated using received quantity as the denominator.
5. Pending material POs include partially received and fully pending POs.
6. Blank actual receipt dates represent POs without recorded receipt.

## 6. Recommended Dashboard Visuals

| Visual | Purpose |
|---|---|
| KPI Cards | Overall procurement performance |
| Bar Chart | Vendor-wise PO value |
| Column Chart | Vendor-wise on-time delivery percentage |
| Bar Chart | Vendor-wise receipt completion |
| Column Chart | Vendor-wise defect rate |
| Donut Chart | On Time, Late and Pending PO distribution |
| Matrix | Vendor performance comparison |
| Detail Table | PO-level delivery and quality information |

## 7. Supplier Risk Classification

Use the following proposed management thresholds:

| Risk | On-Time Delivery | Receipt Completion | Defect Rate |
|---|---:|---:|---:|
| Low | >=90% | >=95% | <=2% |
| Medium | >=70% | >=85% | <=5% |
| High | Does not meet Medium conditions | | |

A supplier is Low Risk only when all three Low thresholds are achieved.

A supplier is Medium Risk when all three Medium thresholds are achieved but the Low Risk conditions are not met.

All other suppliers are High Risk.

These are proposed internal dashboard thresholds and should be approved by management before operational use.

## 8. Basic DAX Measures

Total POs =
DISTINCTCOUNT(VendorPO[PO_ID])

Total PO Value =
SUM(VendorPO[PO_Value])

Total Ordered Qty =
SUM(VendorPO[Qty_Ordered])

Total Received Qty =
SUM(VendorPO[Qty_Received])

Pending Quantity =
[Total Ordered Qty] - [Total Received Qty]

Receipt Completion % =
DIVIDE([Total Received Qty], [Total Ordered Qty], 0)

On-Time POs =
CALCULATE(
    DISTINCTCOUNT(VendorPO[PO_ID]),
    FILTER(
        VendorPO,
        NOT ISBLANK(VendorPO[Actual_Receipt_Date])
            && VendorPO[Actual_Receipt_Date] <= VendorPO[Promised_Date]
    )
)

Received POs =
CALCULATE(
    DISTINCTCOUNT(VendorPO[PO_ID]),
    FILTER(
        VendorPO,
        NOT ISBLANK(VendorPO[Actual_Receipt_Date])
    )
)

On-Time Delivery % =
DIVIDE([On-Time POs], [Received POs], 0)

Total Defective Qty =
SUM(VendorPO[Defective_Qty])

Defect Rate % =
DIVIDE([Total Defective Qty], [Total Received Qty], 0)

Pending Material POs =
CALCULATE(
    DISTINCTCOUNT(VendorPO[PO_ID]),
    FILTER(
        VendorPO,
        VendorPO[Qty_Received] < VendorPO[Qty_Ordered]
    )
)

## 9. Sample Dataset Management Summary

The sample contains eight POs across four vendors.

| KPI | Sample Result |
|---|---:|
| Total POs | 8 |
| Total PO Value | Rs. 14,15,000 |
| Total Ordered Qty | 500 |
| Total Received Qty | 423 |
| Pending Quantity | 77 |
| On-Time POs | 4 |
| POs with Receipt Dates | 7 |
| On-Time Delivery | 57.14% |
| Receipt Completion | 84.60% |
| Defective Quantity | 18 |
| Defect Rate | 4.26% |
| Pending Material POs | 3 |

## 10. Management Insights

1. Four of seven POs with recorded receipt dates were delivered on time.
2. Overall receipt completion is 84.60%.
3. Seventy-seven units remain pending across three POs.
4. Eighteen defective units were recorded.
5. Vendor performance should be reviewed using delivery, receipt and quality together.

## 11. Recommended Management Actions

- Review delayed deliveries with suppliers.
- Follow up on pending quantities and supplier commitments.
- Initiate corrective action for recurring quality defects.
- Review supplier performance monthly.
- Consider improvement plans for high-risk suppliers.
- Recognise suppliers consistently meeting delivery and quality targets.

## 12. Assumptions and Limitations

- All sample records are fictional.
- Each row represents one PO.
- One actual receipt date is recorded per PO.
- Partial receipts are represented through Qty_Received.
- Actual production data may require multiple receipt transactions and a separate defect history table.
- Risk classification thresholds are proposed for demonstration.
- The dataset is not connected to a live ERP or procurement system.

## 13. Test Cases

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC-01 | Check duplicate PO IDs | No duplicate PO IDs |
| TC-02 | Received quantity exceeds ordered quantity | Validation should fail |
| TC-03 | Defective quantity exceeds received quantity | Validation should fail |
| TC-04 | On Time or Late status conflicts with dates | Validation should fail |

## 14. Completion Checklist

- [x] Sample vendor PO dataset created
- [x] Dashboard requirements documented
- [x] KPI definitions documented
- [x] DAX measures included
- [x] Supplier risk classification documented
- [x] Four test scenarios documented
- [ ] Python validation completed
- [ ] README completed
