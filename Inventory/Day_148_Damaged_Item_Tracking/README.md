
# Day 148 – Damaged-Item Tracking Template

## 1. Objective

Create a damaged-item tracking template to record damaged inventory, identify damage stages, track supplier or internal responsibility, and monitor corrective actions until closure.

## 2. Project Files

1. `damaged_item_tracking_template.csv` – Blank reusable tracking template.
2. `damage_tracking_test_cases.csv` – Sample validation test cases.
3. `README.md` – Project documentation.

## 3. Tracking Information

The template captures:

- Damage ID and reported date
- APAR Purchase Order reference
- Item code and item description
- Received quantity and damaged quantity
- Damage stage and damage category
- Damage description and detected-by details
- Supplier name and responsibility
- Required corrective action and disposition
- Status, action owner and closure dates
- Remarks

## 4. Damage Stages

| Damage Stage | Example |
|---|---|
| Transit | Camera damaged during courier transportation |
| Incoming QC | HDD found physically damaged during inspection |
| Storage | Router damaged while stored in warehouse |
| Installation | DCUPS damaged during installation |

## 5. Damage Categories

- Physical Damage
- Electrical Damage
- Functional Defect
- Packaging Damage

## 6. Sample Validation Test Cases

| Test Case | Received Qty | Damaged Qty | Expected Result |
|---|---:|---:|---|
| TC-001 – Valid damaged quantity | 20 | 2 | ACCEPT |
| TC-002 – Zero damaged quantity | 20 | 0 | REJECT |
| TC-003 – Damaged quantity exceeds received | 20 | 25 | REJECT |

### Validation Rules

1. Received quantity must be greater than zero.
2. Damaged quantity must be greater than zero.
3. Damaged quantity cannot exceed received quantity.

## 7. Corrective Action Options

- Supplier replacement
- Repair
- Credit note
- Courier claim
- Internal investigation
- Material segregation

## 8. Suggested Status Flow

Open → In Progress → Closed

The action owner should update the status and closure date based on actual progress.

## 9. Business Benefits

- Improves visibility of damaged inventory.
- Helps identify recurring supplier and courier damage.
- Supports supplier performance reviews.
- Tracks replacement and repair follow-ups.
- Helps prevent damaged material from entering usable inventory.
- Maintains an auditable record of corrective actions.

## 10. Assumptions

- Sample test cases are for learning and demonstration.
- Responsibility and corrective action must be established after investigation.
- A damaged item should be segregated until its disposition is approved.
- The template is a tracking tool, not an automatic approval or financial settlement system.

## 11. Project Status

CSV templates created and verified.

Three validation test cases documented.

GitHub commit and daily tracker completion: Pending.
