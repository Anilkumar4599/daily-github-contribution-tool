# Day 155 – Useful DAX Measures for Inventory Analysis

## 1. Objective

Document simple DAX measures for inventory analysis in Power BI.

The measures help monitor:

- Total inventory items

- Opening stock

- Material received

- Material issued

- Closing stock

- Inventory value

- Items below minimum stock

- Stock status

## 2. Sample Inventory Data

Create a Power BI table named Inventory.

| ItemID | ItemName | OpeningQty | ReceivedQty | IssuedQty | MinimumStock | UnitCost |

|---|---|---:|---:|---:|---:|---:|

| I001 | Main Unit | 20 | 10 | 8 | 5 | 12000 |

| I002 | Camera | 15 | 5 | 12 | 10 | 4500 |

| I003 | Sensor | 30 | 0 | 10 | 15 | 1800 |

| I004 | HDD | 12 | 8 | 15 | 8 | 3500 |

| I005 | Cable | 50 | 20 | 25 | 20 | 250 |

Assumption: Each row represents one item for one reporting period. ItemID is unique in this sample.

## 3. Useful DAX Measures

### Measure 1 – Total Items

    Total Items =

    DISTINCTCOUNT(Inventory[ItemID])

Logic: Counts unique inventory items.

Expected result: 5

### Measure 2 – Total Opening Stock

    Total Opening Stock =

    SUM(Inventory[OpeningQty])

Logic: Adds the opening stock quantity.

Expected result: 127 units

### Measure 3 – Total Received Quantity

    Total Received Qty =

    SUM(Inventory[ReceivedQty])

Logic: Calculates total material received.

Expected result: 43 units

### Measure 4 – Total Issued Quantity

    Total Issued Qty =

    SUM(Inventory[IssuedQty])

Logic: Calculates total material issued.

Expected result: 70 units

### Measure 5 – Closing Stock Quantity

    Closing Stock Qty =

    [Total Opening Stock]

        + [Total Received Qty]

        - [Total Issued Qty]

Logic: Opening stock plus receipts minus issues.

Expected result: 100 units

### Measure 6 – Total Inventory Value

    Total Inventory Value =

    SUMX(

        Inventory,

        (

            Inventory[OpeningQty]

            + Inventory[ReceivedQty]

            - Inventory[IssuedQty]

        ) \* Inventory[UnitCost]

    )

Logic: Calculates each item's closing stock value and adds the results.

Expected result: Rs. 364,750

### Measure 7 – Items Below Minimum Stock

    Items Below Minimum Stock =

    COUNTROWS(

        FILTER(

            Inventory,

            Inventory[OpeningQty]

                + Inventory[ReceivedQty]

                - Inventory[IssuedQty]

                < Inventory[MinimumStock]

        )

    )

Logic: Counts items whose closing quantity is below minimum stock.

Expected result: 2 items

### Measure 8 – Stock Status

    Stock Status =

    IF(

        [Closing Stock Qty] < MAX(Inventory[MinimumStock]),

        "Reorder Required",

        "Stock OK"

    )

Logic: Compares closing stock with minimum stock.

Use this measure in an item-level table visual with ItemName.

The grand total is not an overall stock-status classification.

## 4. Expected Output

### Inventory KPI Summary

| KPI | Expected Output |

|---|---:|

| Total Items | 5 |

| Total Opening Stock | 127 |

| Total Received Quantity | 43 |

| Total Issued Quantity | 70 |

| Closing Stock Quantity | 100 |

| Total Inventory Value | Rs. 364,750 |

| Items Below Minimum Stock | 2 |

### Item-wise Closing Stock Analysis

| Item | Closing Stock | Minimum Stock | Expected Status |

|---|---:|---:|---|

| Main Unit | 22 | 5 | Stock OK |

| Camera | 8 | 10 | Reorder Required |

| Sensor | 20 | 15 | Stock OK |

| HDD | 5 | 8 | Reorder Required |

| Cable | 45 | 20 | Stock OK |

## 5. Basic Calculation Validation

Closing Stock = Opening Stock + Received Quantity - Issued Quantity

127 + 43 - 70 = 100 units

Inventory Value:

- Main Unit: 22 x 12,000 = Rs. 264,000

- Camera: 8 x 4,500 = Rs. 36,000

- Sensor: 20 x 1,800 = Rs. 36,000

- HDD: 5 x 3,500 = Rs. 17,500

- Cable: 45 x 250 = Rs. 11,250

Total Inventory Value = Rs. 364,750

Items below minimum stock:

- Camera: 8 against minimum 10

- HDD: 5 against minimum 8

Total items requiring reorder: 2

## 6. Recommended Power BI Visuals

| Visual | Recommended Measure |

|---|---|

| KPI Card | Total Items |

| KPI Card | Closing Stock Qty |

| KPI Card | Total Inventory Value |

| KPI Card | Items Below Minimum Stock |

| Bar Chart | Closing Stock Qty by ItemName |

| Column Chart | Received Qty versus Issued Qty |

| Table | ItemName, Closing Stock, Minimum Stock, Stock Status |

## 7. Important Learning Notes

1\. SUM adds values from a column.

2\. DISTINCTCOUNT counts unique values.

3\. SUMX calculates an expression row by row and adds the results.

4\. FILTER returns rows satisfying a condition.

5\. COUNTROWS counts rows in a table expression.

6\. IF checks a condition and returns a result.

7\. Measures respond to report filters and slicers.

## 8. Assumptions and Limitations

- Each item has one record for the selected reporting period.

- Unit cost is the applicable cost for the period.

- Inventory value uses closing quantity multiplied by unit cost.

- GST is not included.

- Minimum stock is treated as the reorder threshold.

- This is a learning example, not a complete inventory valuation system.

## 9. Completion Checklist

| Requirement | Expected |

|---|---|

| DAX measures documented | 8 |

| Sample inventory data included | Yes |

| DAX logic explained | Yes |

| Expected results included | Yes |

| Calculation validation included | Yes |

| Power BI visual recommendations included | Yes |
