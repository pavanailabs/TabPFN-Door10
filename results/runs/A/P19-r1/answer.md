# Which October-2011 customers are likely to order again, 25 Nov – 8 Dec 2011?

**194 of the 1,361 customers who ordered in October 2011 are more likely than not (probability of 50% or more) to place an order in the next two weeks.** In total we expect about **360** of the 1,361 to order. The full ranked list is in `frame/predictions.csv`.

The 15 most likely customers:

| CustomerID | Chance of ordering | Orders, same 2 weeks last year | Orders, last 28 days |
|---:|---:|---:|---:|
| 17841 | 99% | 6 | 16 |
| 14606 | 98% | 4 | 8 |
| 15311 | 98% | 5 | 9 |
| 14527 | 97% | 3 | 5 |
| 14911 | 97% | 9 | 30 |
| 13089 | 97% | 3 | 8 |
| 12971 | 96% | 6 | 12 |
| 13798 | 95% | 2 | 5 |
| 14096 | 94% | 0 | 4 |
| 12748 | 94% | 18 | 35 |
| 14646 | 93% | 6 | 12 |
| 16422 | 93% | 2 | 4 |
| 15039 | 93% | 2 | 4 |
| 13408 | 93% | 3 | 5 |
| 14156 | 91% | 2 | 4 |

## Why this is a prediction
The data ends on 2011-11-24. "Likely" and "the next two weeks" (25 Nov – 8 Dec 2011) refer to a period the file does not cover yet, so I forecast it. I did not look it up.

## How sure
I tested the method on the last two weeks I could check (11–24 Nov 2011), using the same 1,361 customers:
- Of the 30 customers it ranked most likely, **26 did order**. Of its top 100, 80 did.
- Of the 188 customers it gave 50% or more, 138 ordered (73%).
- It ranks customers well (AUC 0.76) but is **somewhat cautious**: it expected about 348 to order, and 445 did. The real number in the coming window may therefore be higher than 360, especially with the pre-Christmas rush. Use the list as a ranking, not an exact headcount.

## Method
The model is TabPFN (classification). Each row is one customer at one start date, stepped back every 14 days from 2011-11-25. Features come only from orders placed before that start date: order counts over the last 7, 28, 91 and 365 days, orders in the same window last year, days since the first and last order, distinct products, average price and quantity, and country. The label is whether the customer placed one or more orders in the following 14 days.

October customers were found with:
```python
d = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
o = d[(d.InvoiceDate >= '2011-10-01') & (d.InvoiceDate < '2011-11-01')].dropna(subset=['CustomerID'])
ids = sorted(o.CustomerID.astype(int).unique())   # 1,361 customers
```
spec.json:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "CustomerID",
 "measure": {"agg": "nunique", "column": "Invoice"}, "horizon_days": 14,
 "predict_from": "2011-11-25", "target": {"type": "any"},
 "filter": "CustomerID == CustomerID", "entities": ["<1,361 October ids>"],
 "distinct_cols": ["StockCode"], "mean_cols": ["Price", "Quantity"],
 "static_cols": ["Country"], "origin_step_days": 14, "backtest": true}
```
