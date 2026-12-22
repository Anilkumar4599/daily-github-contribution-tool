# Day 157 – Defect Dashboard Requirements

## 1. Objective

Design a Power BI dashboard to monitor QC defects across projects,
kits and item categories.

The dashboard should help management identify:
- Total defects recorded
- Critical and High severity defects
- Open and unresolved defects
- Defects awaiting retesting
- Defect root causes
- Responsible defect owners
- Defect closure performance

Reporting period: December 2026.

## 2. Dashboard Audience

- CEO and Senior Management
- Head of Procurement
- QC Manager and QC Leads
- Hardware and Technical Teams
- Supplier Management Team
- Project Managers

## 3. Dashboard Filters

Recommended slicers:

1. QC Date
2. Project
3. Item Category
4. Defect Severity
5. Defect Status
6. Defect Owner
7. Root Cause Category

All dashboard visuals should respond to the selected filters.

## 4. Management KPI Cards

| KPI | Calculation |
|---|---|
| Total Defects | Count of unique Defect_ID |
| Closed Defects | Count of defects with Closed status |
| Unresolved Defects | Total defects minus closed defects |
| Critical/High Unresolved | Critical or High defects not closed |
| Closure Rate | Closed defects divided by total defects |
| Retest Pending | Count of defects with Retest Pending status |

## 5. Recommended Dashboard Layout

### Section A – Overall Defect Performance

Recommended visual: KPI Cards

Display:
- Total Defects
- Closed Defects
- Unresolved Defects
- Critical/High Unresolved
- Closure Rate
- Retest Pending

Purpose:
Provide management with an immediate view of QC performance.

### Section B – Severity Analysis

Recommended visual: Donut Chart

Categories:
- Critical
- High
- Medium
- Low

Purpose:
Identify the severity distribution of reported defects.

### Section C – Defect Status Analysis

Recommended visual: Bar Chart

Categories:
- Open
- In Progress
- Retest Pending
- Closed

Purpose:
Monitor defect progress and closure.

### Section D – Project-wise Defect Analysis

Recommended visual: Clustered Bar Chart

Axis: Project
Values: Defect Count

Purpose:
Identify projects generating higher defect volumes.

### Section E – Root Cause Analysis

Recommended visual: Bar Chart

Axis: Root Cause Category
Values: Defect Count

Purpose:
Identify recurring causes and improvement opportunities.

### Section F – Defect Owner Analysis

Recommended visual: Bar Chart or Table

Fields:
- Defect Owner
- Total Assigned Defects
- Open Defects
- Closed Defects

Purpose:
Monitor responsibility and follow-up.

### Section G – Defect Details

Recommended visual: Power BI Table

| Defect ID | Project | Kit ID | Item Category | Severity | Status | Owner | Root Cause |
|---|---|---|---|---|---|---|---|
| DF-001 | BFSI | KIT-1001 | Main Unit | Critical | Open | Hardware | Component Failure |
| DF-002 | BFSI | KIT-1002 | Camera | High | In Progress | Vendor | Manufacturing Defect |
| DF-003 | Retail | KIT-2001 | Sensor | Medium | Closed | QC | QC Process |
| DF-004 | Retail | KIT-2002 | HDD | Low | Closed | Supplier | Supplier Quality |
| DF-005 | ATM Upgrade | KIT-3001 | Main Unit | High | Retest Pending | Hardware | Assembly Error |
| DF-006 | BFSI | KIT-1003 | Cable | Medium | Open | Field Team | Installation Damage |
| DF-007 | Other Projects | KIT-4001 | Camera | Low | Closed | QC | QC Process |
| DF-008 | ATM Upgrade | KIT-3002 | Sensor | Critical | In Progress | Vendor | Component Failure |

Purpose:
Allow management and QC teams to review individual defects.

## 6. Expected Dashboard Output

| KPI | Expected Result |
|---|---:|
| Total Defects | 8 |
| Closed Defects | 3 |
| Unresolved Defects | 5 |
| Critical/High Unresolved | 4 |
| Closure Rate | 37.50% |
| Retest Pending | 1 |

### Severity Distribution

| Severity | Defect Count |
|---|---:|
| Critical | 2 |
| High | 2 |
| Medium | 2 |
| Low | 2 |

### Status Distribution

| Status | Defect Count |
|---|---:|
| Open | 2 |
| In Progress | 2 |
| Retest Pending | 1 |
| Closed | 3 |

## 7. Basic DAX Measures

Total Defects =
DISTINCTCOUNT(DefectData[Defect_ID])

Closed Defects =
CALCULATE(
    [Total Defects],
    DefectData[Defect_Status] = "Closed"
)

Unresolved Defects =
[Total Defects] - [Closed Defects]

Closure Rate =
DIVIDE(
    [Closed Defects],
    [Total Defects],
    0
)

Retest Pending =
CALCULATE(
    [Total Defects],
    DefectData[Defect_Status] = "Retest Pending"
)

Critical High Unresolved =
CALCULATE(
    [Total Defects],
    FILTER(
        DefectData,
        DefectData[Defect_Severity] IN {"Critical", "High"}
            && DefectData[Defect_Status] <> "Closed"
    )
)

Format Closure Rate as Percentage in Power BI.

## 8. Management Insights from Sample Data

1. Eight defects have been recorded across four projects.
2. Three defects are closed.
3. Five defects remain unresolved.
4. Four unresolved defects have Critical or High severity.
5. Two defects are Critical and require priority attention.
6. One defect is awaiting retesting.
7. The sample closure rate is 37.50%.

These are fictional learning observations, not actual company
performance figures.

## 9. Assumptions and Limitations

1. All sample records are fictional.
2. Each row represents one unique defect.
3. Defect_ID is the unique identifier.
4. Severity is limited to Critical, High, Medium and Low.
5. Status is limited to Open, In Progress, Retest Pending and Closed.
6. A closed defect must have a Closure_Date.
7. A non-closed defect must not have a Closure_Date.
8. Retest_Due_Date cannot be earlier than QC_Date.
9. Closure_Date cannot be earlier than QC_Date.
10. Closure Rate is calculated as closed defects divided by total defects.
11. Unresolved defects include Open, In Progress and Retest Pending.
12. The sample does not contain defect history or multiple retest records.
13. The dataset is not connected to a live ERP or QC system.

## 10. Management Actions

| Condition | Recommended Action |
|---|---|
| Critical defect is open | Immediate QC and management escalation |
| High defect remains unresolved | Assign owner and target closure date |
| Retest is pending | Coordinate retesting with QC |
| Repeated component failure | Conduct supplier root cause analysis |
| High project defect volume | Review project-specific quality controls |
| Closure is delayed | Review owner follow-up and corrective action |

## 11. Dashboard Design Recommendations

- Place KPI cards at the top.
- Use severity and status charts in the middle.
- Display project and root cause analysis below.
- Keep defect-level details at the bottom.
- Highlight Critical defects in red.
- Highlight High severity in amber.
- Highlight Closed defects in green.
- Use filters consistently across all visuals.

## 12. Completion Checklist

| Requirement | Expected Result |
|---|---|
| Sample defect dataset | 8 records |
| Dashboard requirements | Documented |
| KPI definitions | Included |
| DAX measures | 6 |
| Expected output | Included |
| Assumptions | Documented |
| Management actions | Included |
| Input validation | 10 checks passed |
