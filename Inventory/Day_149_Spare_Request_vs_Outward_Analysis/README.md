\# Day 149 – Spare Request vs Outward Analysis



\## 1. Objective



Build an inventory analysis report comparing spare-material requests against actual outward quantities issued to projects or service teams.



The report identifies pending spare requirements and calculates fulfilment percentage.



\## 2. Project Files



\- `spare\_request\_outward.csv` – Sample spare request input data.

\- `spare\_request\_outward\_analysis.py` – Python analysis and validation program.

\- `README.md` – Project documentation.



\## 3. Sample Input



| Request ID | Project | Item | Requested | Outward |

|---|---|---|---:|---:|

| REQ-001 | Bangalore | 2TB WD HDD | 10 | 8 |

| REQ-002 | Chennai | 4G Router | 5 | 5 |

| REQ-003 | Hyderabad | Lobby Camera | 12 | 9 |

| REQ-004 | Pune | DCUPS | 4 | 2 |

| REQ-005 | Mumbai | ATM Main Unit | 3 | 3 |



\## 4. Calculation Logic



Pending Quantity = Requested Quantity - Outward Quantity



Fulfilment Percentage = (Total Outward Quantity / Total Requested Quantity) × 100



\## 5. Expected Report Output



| KPI | Result |

|---|---:|

| Total Spare Requests | 5 |

| Total Requested Quantity | 34 units |

| Total Outward Quantity | 27 units |

| Total Pending Quantity | 7 units |

| Fulfilment Percentage | 79.41% |



\## 6. Pending Spare Requirements



| Project | Item | Pending Quantity |

|---|---|---:|

| Bangalore | 2TB WD Surveillance HDD | 2 |

| Hyderabad | Lobby Camera | 3 |

| Pune | DCUPS | 2 |



\## 7. Input Validation



The Python program checks:



\- CSV file availability.

\- Required column headers.

\- Mandatory request and item details.

\- Duplicate request IDs.

\- Valid request date format (YYYY-MM-DD).

\- Non-negative whole-number quantities.

\- Requested quantity must be greater than zero.

\- Outward quantity cannot exceed requested quantity.

\- Empty inventory records are rejected.



Validation test completed: An outward quantity of 12 against a request of 10 was correctly rejected.



\## 8. Business Benefits



\- Identifies pending spare requirements.

\- Helps inventory teams prioritize material outward.

\- Improves visibility of project-wise spare fulfilment.

\- Supports service-team follow-ups.

\- Helps procurement identify recurring shortages.

\- Provides a simple management reporting view.



\## 9. Assumptions



\- Sample data is for learning and demonstration.

\- Outward quantity represents material issued against a request.

\- Pending quantity is calculated as requested minus outward.

\- Partial outward is allowed.

\- The sample report does not independently verify physical stock availability.



\## 10. How to Run



```bash

python "Inventory/Day\_149\_Spare\_Request\_vs\_Outward\_Analysis/spare\_request\_outward\_analysis.py"

```



\## 11. Learning Outcomes



\- Reading CSV data using Python.

\- Validating spare request records.

\- Calculating pending material quantities.

\- Calculating fulfilment percentage.

\- Preparing item-wise and project-wise analysis.

\- Identifying pending spare requirements.



\## 12. Project Status



Sample input created and verified.



Python analysis executed successfully.



Outward quantity validation tested successfully.



GitHub commit and daily tracker completion: Pending.



