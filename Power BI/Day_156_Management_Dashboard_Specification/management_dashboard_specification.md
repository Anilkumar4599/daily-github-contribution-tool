# Day 156 – Management Dashboard Specification

## 1. Dashboard Objective

Design a Power BI management dashboard to provide a consolidated
view of business performance across Procurement, Shipment, QC
and Purchase Order delivery.

The dashboard should help senior management understand:
- Procurement investment
- Project-wise purchase value
- Planned versus shipped kits
- Pending shipment quantities
- QC pass and failure performance
- Supplier purchase order delivery performance

Reporting Period: December 2026

## 2. Dashboard Audience

- CEO
- Senior Management
- Head of Procurement
- QC Management
- Shipment and Inventory Management
- Project Managers

## 3. Dashboard Filters

Recommended Power BI slicers:

1. Reporting Month
2. Project

The filters should allow management to view the selected
reporting period and individual project performance.

## 4. Management KPI Cards

| KPI | Calculation |
|---|---|
| Total Procurement Value | Sum of ProcurementValueINR |
| Total Projects | Distinct count of Project |
| Total Kits Planned | Sum of KitsPlanned |
| Total Kits Shipped | Sum of KitsShipped |
| Pending Kits | Planned Kits minus Shipped Kits |
| QC Pass Rate | QC Passed divided by QC Tested |
| PO On-Time Rate | POs On Time divided by POs Raised |

## 5. Recommended Dashboard Layout

### Section A – Overall Business Performance

Recommended visual: KPI Cards

Display:
- Procurement Value
- Total Projects
- Total Kits Planned
- Total Kits Shipped
- Pending Kits
- QC Pass Rate
- PO On-Time Rate

Purpose:
Provide management with a quick understanding of overall
business performance.

### Section B – Procurement Performance

Recommended visual: Clustered Bar Chart

Axis: Project
Values: Procurement Value

Purpose:
Identify projects with higher procurement investment.

### Section C – Shipment Performance

Recommended visual: Clustered Column Chart

Axis: Project
Values:
- Kits Planned
- Kits Shipped

Purpose:
Compare planned shipment quantities with actual shipped
quantities project by project.

### Section D – Quality Performance

Recommended visual: Donut Chart

Values:
- QC Passed
- QC Failed

Purpose:
Understand overall QC performance and failure levels.

### Section E – Purchase Order Performance

Recommended visual: Bar Chart

Axis: Project
Values:
- POs Raised
- POs On Time

Purpose:
Monitor purchase order delivery performance.

### Section F – Management Summary Table

Recommended visual: Power BI Table

| Project | Procurement Value | Planned Kits | Shipped Kits | Pending Kits | QC Passed | QC Failed |
|---|---:|---:|---:|---:|---:|---:|
| BFSI | 450000 | 130 | 120 | 10 | 120 | 5 |
| Retail | 300000 | 88 | 80 | 8 | 80 | 5 |
| ATM Upgrade | 250000 | 65 | 60 | 5 | 60 | 2 |
| Other Projects | 150000 | 47 | 40 | 7 | 40 | 2 |

Purpose:
Provide detailed project-wise performance in one place.

## 6. Sample Dataset Summary

The sample dataset contains:

- Reporting month: December 2026
- Projects: 4
- Total procurement value: Rs. 11,50,000
- Total kits planned: 330
- Total kits shipped: 300
- Total QC tested: 314
- Total QC passed: 300
- Total QC failed: 14
- Total POs raised: 23
- Total POs on time: 19

## 7. Expected Management Dashboard Output

| KPI | Expected Result |
|---|---:|
| Procurement Value | Rs. 11,50,000 |
| Total Projects | 4 |
| Kits Planned | 330 |
| Kits Shipped | 300 |
| Pending Kits | 30 |
| Shipment Achievement | 90.91% |
| QC Pass Rate | 95.54% |
| QC Failed | 14 |
| POs Raised | 23 |
| POs On-Time | 19 |
| PO On-Time Rate | 82.61% |

## 8. Basic DAX Measure Definitions

Total Procurement Value =
SUM(ManagementData[ProcurementValueINR])

Total Projects =
DISTINCTCOUNT(ManagementData[Project])

Total Kits Planned =
SUM(ManagementData[KitsPlanned])

Total Kits Shipped =
SUM(ManagementData[KitsShipped])

Pending Kits =
[Total Kits Planned] - [Total Kits Shipped]

QC Pass Rate =
DIVIDE(
    SUM(ManagementData[QCPassed]),
    SUM(ManagementData[QCTested]),
    0
)

Shipment Achievement =
DIVIDE(
    [Total Kits Shipped],
    [Total Kits Planned],
    0
)

PO On-Time Rate =
DIVIDE(
    SUM(ManagementData[POsOnTime]),
    SUM(ManagementData[POsRaised]),
    0
)

## 9. Business Insights from Sample Data

1. BFSI has the highest procurement investment at Rs. 4,50,000.
2. Total pending shipment quantity is 30 kits.
3. Overall shipment achievement is 90.91%.
4. Overall QC pass rate is 95.54%.
5. There are 14 QC failures in the sample.
6. PO on-time performance is 82.61%.

These are sample management observations, not actual
company performance figures.

## 10. Assumptions and Limitations

1. All sample data is fictional and created for learning.
2. The reporting period is December 2026.
3. Each row represents one project for the reporting period.
4. Procurement values are assumed to be in INR and exclude GST.
5. Kits shipped cannot exceed kits planned.
6. QC tested quantity equals QC passed plus QC failed.
7. POs on time cannot exceed total POs raised.
8. Pending kits are calculated as planned kits minus shipped kits.
9. Shipment achievement is calculated using total shipped
   quantity divided by total planned quantity.
10. QC pass rate is calculated using total passed quantity
    divided by total tested quantity.
11. PO on-time rate is calculated using on-time POs divided
    by total POs raised.
12. The dataset is not connected to any live ERP or company system.

## 11. Management Dashboard Design Recommendations

- Use a clean and professional management layout.
- Display KPI cards at the top.
- Place procurement and shipment charts in the middle.
- Display QC and PO performance below the KPI section.
- Include the project-wise management table at the bottom.
- Use red highlighting for pending shipments and QC failures.
- Use green highlighting for successful performance.
- Keep all KPI calculations consistent with the selected filters.

## 12. Completion Checklist

| Requirement | Expected Result |
|---|---|
| Sample dataset | 4 project records |
| Procurement metrics | Included |
| Shipment metrics | Included |
| QC metrics | Included |
| PO delivery metrics | Included |
| Management dashboard layout | Documented |
| Expected output | Documented |
| Assumptions | Documented |
| Basic DAX definitions | Included |

