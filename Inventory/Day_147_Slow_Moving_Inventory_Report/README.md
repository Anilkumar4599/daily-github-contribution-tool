\# Day 147 – Slow-Moving Inventory Report



\## 1. Objective



Create a simple inventory report to identify slow-moving and never-issued stock, calculate inventory value, and highlight items requiring management attention.



\## 2. Project Files



\- `slow\_moving\_inventory.csv` – Sample inventory input data.

\- `slow\_moving\_inventory\_report.py` – Python report and validation logic.

\- `README.md` – Project documentation.



\## 3. Classification Logic



The report uses the following sample classification rules:



| Days Since Last Issue | Classification |

|---|---|

| 0–30 days | Active |

| 31–90 days | Watch |

| More than 90 days | Slow Moving |

| Blank issue date | Never Issued |



\## 4. Sample Report Results



Reporting Date: 01 December 2026



| KPI | Result |

|---|---:|

| Total Inventory Items | 5 |

| Total Stock Quantity | 70 units |

| Total Inventory Value | ₹4,63,500 |

| Slow-Moving Items | 2 |

| Slow-Moving Stock Value | ₹82,000 |

| Never-Issued Items | 1 |

| Never-Issued Stock Value | ₹87,500 |



\## 5. Item-wise Classification



| Item | Days | Classification |

|---|---:|---|

| 2TB WD Surveillance HDD | 11 | Active |

| 4G Router | 77 | Watch |

| Lobby Camera | 139 | Slow Moving |

| DCUPS | 214 | Slow Moving |

| ATM Main Unit | No issue date | Never Issued |



\## 6. Input Validation



The Python program validates:



\- CSV file availability.

\- Required column headers.

\- Item code and item name.

\- Duplicate item codes.

\- Non-negative whole-number stock quantities.

\- Valid and non-negative unit costs.

\- Correct issue date format (YYYY-MM-DD).

\- Future issue dates are not allowed.

\- Empty inventory records.



Validation test completed: A negative stock quantity of -5 was correctly rejected.



\## 7. Key Business Observations



\- ₹82,000 is held in slow-moving inventory.

\- ₹87,500 is held in never-issued inventory.

\- Both categories require review by the inventory/procurement team.

\- Management can investigate demand, stock allocation, redeployment and future purchasing requirements.



These values indicate review priorities, not confirmed financial losses.



\## 8. Assumptions



\- Sample reporting date: 01 December 2026.

\- Slow-moving threshold: More than 90 days without an issue.

\- Blank issue date is classified as Never Issued.

\- Stock value = Current Stock × Unit Cost.

\- Sample data is for learning and demonstration purposes.

\- Classification thresholds should be aligned with company inventory policy before operational use.



\## 9. How to Run



```bash

python "Inventory/Day\_147\_Slow\_Moving\_Inventory\_Report/slow\_moving\_inventory\_report.py"

```



\## 10. Learning Outcomes



\- Reading inventory data using Python CSV.

\- Calculating stock value.

\- Classifying inventory based on issue dates.

\- Identifying slow-moving and never-issued items.

\- Applying input validation.

\- Generating management-focused inventory reports.



\## 11. Project Status



Development, report execution and negative-stock validation completed.



GitHub commit and daily tracker completion: Pending.