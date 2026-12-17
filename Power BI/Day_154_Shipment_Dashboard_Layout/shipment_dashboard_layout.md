# Day 154 – Shipment Performance Dashboard Layout

## 1. Project Objective

Design a Power BI dashboard to monitor shipment performance across:
- New Kit shipments
- Spare shipments
- Reverse Pickup shipments
- BFSI projects
- Other projects

The dashboard should help management understand shipment volumes, delivery status, pending shipments, delayed shipments and reverse pickup progress.

## 2. Dashboard Page Layout

### Dashboard Title
Shipment Performance Dashboard

### Dashboard Filters / Slicers
- Shipment Date
- Project
- Shipment Type
- Shipment Status

### KPI Cards

| KPI | Description |
|---|---|
| Total Shipment Records | Total number of shipment records |
| Total Units | Total quantity across all shipment records |
| Forward Shipments | Number of New Kit and Spare shipments |
| Reverse Pickup Requests | Number of reverse pickup records |
| Delivered Shipments | Forward shipments marked Delivered |
| Delayed Shipments | Forward shipments marked Delayed |
| Pending Reverse Pickups | Reverse pickups awaiting completion |

### Visual 1 – Shipment Type Analysis

Recommended visual: Clustered column chart

- New Kit shipment quantity
- Spare shipment quantity
- Reverse Pickup quantity

Purpose: Compare shipment quantities by shipment type.

### Visual 2 – Shipment Status Analysis

Recommended visual: Donut chart or bar chart

- Delivered
- In Transit
- Pending Dispatch
- Delayed
- Pickup Completed
- Pending Pickup

Purpose: Understand the current status distribution.

### Visual 3 – Project-wise Shipment Analysis

Recommended visual: Bar chart

- BFSI
- Retail
- Other Projects

Purpose: Compare shipment volumes across projects.

### Visual 4 – Shipment Trend

Recommended visual: Line chart

- X-axis: Shipment Date
- Y-axis: Shipment Record Count

Purpose: Identify shipment activity trends over time.

### Visual 5 – Reverse Pickup Monitoring

Recommended visual: Table or bar chart

- Project
- Reverse Pickup Requests
- Completed Pickups
- Pending Pickups
- Pending Quantity

Purpose: Monitor reverse pickup closure.

### Detailed Shipment Table

| Shipment ID | Date | Project | Type | Qty | Status | Expected Delivery | Actual Delivery |
|---|---|---|---|---:|---|---|---|
| SHP-001 | 01-Dec-2026 | BFSI | New Kit | 10 | Delivered | 04-Dec-2026 | 03-Dec-2026 |
| SHP-002 | 02-Dec-2026 | BFSI | Spare | 5 | Delivered | 05-Dec-2026 | 05-Dec-2026 |
| SHP-003 | 03-Dec-2026 | BFSI | Reverse Pickup | 2 | Pickup Completed | 07-Dec-2026 | 06-Dec-2026 |
| SHP-004 | 04-Dec-2026 | Retail | New Kit | 8 | In Transit | 08-Dec-2026 | |
| SHP-005 | 05-Dec-2026 | Retail | Spare | 3 | Pending Dispatch | 10-Dec-2026 | |
| SHP-006 | 06-Dec-2026 | BFSI | New Kit | 12 | Delayed | 10-Dec-2026 | |
| SHP-007 | 07-Dec-2026 | Other Projects | Spare | 4 | Delivered | 11-Dec-2026 | 10-Dec-2026 |
| SHP-008 | 08-Dec-2026 | BFSI | Reverse Pickup | 1 | Pending Pickup | 12-Dec-2026 | |

## 3. Example Input

The sample shipment data above contains:

- Total shipment records: 8
- New Kit shipments: 3
- Spare shipments: 3
- Reverse Pickup requests: 2
- Total shipment quantity: 45 units

The data is fictional and is provided only for dashboard design and testing.

## 4. Expected Output

### A. KPI Summary

| KPI | Expected Result |
|---|---:|
| Total Shipment Records | 8 |
| Total Units | 45 |
| Forward Shipments (New Kit + Spare) | 6 |
| Reverse Pickup Requests | 2 |
| Delivered Forward Shipments | 3 |
| Delayed Forward Shipments | 1 |
| Pending Reverse Pickups | 1 |

### B. Shipment Status Summary

| Shipment Status | Shipment Records | Total Qty |
|---|---:|---:|
| Delivered | 3 | 19 |
| In Transit | 1 | 8 |
| Pending Dispatch | 1 | 3 |
| Delayed | 1 | 12 |
| Pickup Completed | 1 | 2 |
| Pending Pickup | 1 | 1 |
| **Grand Total** | **8** | **45** |

### C. Shipment Type Summary

| Shipment Type | Shipment Records | Total Qty |
|---|---:|---:|
| New Kit | 3 | 30 |
| Spare | 3 | 12 |
| Reverse Pickup | 2 | 3 |
| **Grand Total** | **8** | **45** |

### D. Project-wise Summary

| Project | Shipment Records | Total Qty |
|---|---:|---:|
| BFSI | 5 | 30 |
| Retail | 2 | 11 |
| Other Projects | 1 | 4 |
| **Grand Total** | **8** | **45** |

## 5. Dashboard Design Recommendations

- Use a clear and professional management dashboard layout.
- Place KPI cards at the top.
- Keep filters below the dashboard title.
- Use charts in the middle section.
- Place the detailed shipment table at the bottom.
- Highlight delayed shipments using red conditional formatting.
- Highlight delivered shipments using green.
- Highlight pending shipments using amber.
- Keep New Kit, Spare and Reverse Pickup categories clearly distinguishable.

## 6. Business Benefits

1. Provides shipment visibility across projects.
2. Helps identify delayed and pending deliveries.
3. Improves reverse pickup monitoring.
4. Supports project-wise shipment analysis.
5. Helps management monitor shipment performance.
6. Provides a foundation for future Power BI implementation.

## 7. Validation Checklist

| Validation | Expected Result |
|---|---|
| Total shipment records | 8 |
| Total shipment quantity | 45 |
| Shipment type quantities reconcile | 45 |
| Project-wise quantities reconcile | 45 |
| Status-wise quantities reconcile | 45 |
| Example input included | Yes |
| Expected output included | Yes |

## 8. Important Assumptions

- Each input row represents one shipment record.
- Quantity represents the number of units in that shipment.
- New Kit and Spare are treated as forward shipments.
- Reverse Pickup is tracked separately from forward delivery.
- The sample statuses are treated as supplied values; automatic overdue calculation is not part of this layout exercise.
- All sample records are fictional.

