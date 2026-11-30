\# Day 146 – Monthly Inventory KPI Report



\## 1. Project Objective



Build a simple Python-based monthly inventory KPI report using sample ATM E-Surveillance inventory data.



The report automates inventory calculations and identifies items that require replenishment attention.



\*\*Reporting Period:\*\* November 2026



\## 2. Project Files



| File | Description |

|---|---|

| `inventory\_kpi\_sample.csv` | Sample inventory input data |

| `monthly\_inventory\_kpi\_report.py` | Python program for KPI calculations |

| `README.md` | Project documentation |



\## 3. Inventory KPI Definitions



| KPI | Calculation |

|---|---|

| Total SKUs | Count of unique inventory item codes |

| Opening Stock | Total opening quantity |

| Stock Received | Total quantity received |

| Stock Issued | Total quantity issued |

| Closing Stock | Opening Stock + Received - Issued |

| Closing Stock Value | Closing Quantity × Unit Cost |

| Low-Stock Items | Items with closing stock less than or equal to minimum stock |



\## 4. Sample Inventory Data



The sample dataset contains five ATM E-Surveillance inventory items:



\- 2TB WD Surveillance HDD

\- 4G Router

\- Lobby Camera

\- DCUPS

\- ATM Main Unit



\## 5. Actual KPI Results



| KPI | November 2026 Result |

|---|---:|

| Total SKUs | 5 |

| Opening Stock | 69 units |

| Stock Received | 29 units |

| Stock Issued | 28 units |

| Closing Stock | 70 units |

| Closing Stock Value | ₹4,63,500 |

| Low-Stock Items | 1 |



\## 6. Item-wise Inventory Summary



| Item | Closing Stock | Minimum Stock | Status |

|---|---:|---:|---|

| 2TB WD Surveillance HDD | 22 | 10 | OK |

| 4G Router | 14 | 8 | OK |

| Lobby Camera | 16 | 8 | OK |

| DCUPS | 11 | 10 | OK |

| ATM Main Unit | 7 | 8 | LOW STOCK |



\## 7. Management Observation



ATM Main Unit is below its minimum stock level.



\- Available stock: 7 units

\- Minimum stock: 8 units

\- Shortfall against minimum: 1 unit



\*\*Recommended action:\*\* Review upcoming project requirements and initiate replenishment planning.



\## 8. Data Validation



The Python program checks:



1\. Whether the input CSV file exists.

2\. Whether all required columns are available.

3\. Whether item codes and names are present.

4\. Whether duplicate item codes exist.

5\. Whether numeric values are valid non-negative integers.

6\. Whether stock issued exceeds available stock.

7\. Whether the closing stock calculation matches the supplied data.

8\. Whether the dataset contains inventory records.



\## 9. Business Assumptions



\- All quantities are measured in units.

\- Unit costs are assumed to be in Indian Rupees.

\- Unit costs exclude GST.

\- The dataset is sample data created for learning purposes.

\- Closing stock represents the position at the end of November 2026.

\- Minimum stock is the replenishment alert threshold.

\- The report does not include purchase orders, supplier lead times or reserved stock.



\## 10. How to Run the Project



Run the following command from the repository root:



```bash

python "Inventory/Day\_146\_Monthly\_Inventory\_KPI\_Report/monthly\_inventory\_kpi\_report.py"

```



\## 11. Learning Outcomes



Through this project, I practised:



\- Reading CSV files using Python.

\- Validating inventory records.

\- Calculating monthly inventory KPIs.

\- Calculating inventory stock value.

\- Identifying low-stock items.

\- Generating a management-friendly summary.

\- Applying Python automation to procurement and inventory operations.



\## 12. Project Status



\*\*Project:\*\* Day 146 – Monthly Inventory KPI Report



\*\*Status:\*\* Development and calculation verification completed.



\*\*GitHub commit and daily tracker completion:\*\* Pending final verification.



