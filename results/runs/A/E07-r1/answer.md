# IVORY RETRO KITCHEN WALL CLOCK (23428): units sold 25 Nov to 8 Dec 2011

**Forecast: about 51 units.** The 80% range is roughly **5 to 108 units**.

Context:
- The clock is brand new. Its first sale was on 2011-11-17, and it sold **27 units in its first 8 days** (9 orders, UK, EIRE and Germany).
- At the recent pace of the last 28 days, two weeks would be about 14 units. That figure is low because 20 of those 28 days came before the launch. The first 8 days alone work out to about 47 units per two weeks.
- There is no sales history from last year.

## Why this is a prediction
The data ends on 2011-11-24. The question asks about the next 14 days (2011-11-25 to 2011-12-08), and none of those sales are in the file yet.

## How sure
- **This product could not be tested directly.** It did not exist yet on the last date we could check, so the backtest below covers other products.
- **All products:** on the last two-week window we could check (28 Oct to 10 Nov 2011, 3,868 products), the method was off by an average of 44 units per product. The "recent pace" rule was off by 49 and "same as last year" by 88, so TabPFN did best. It also put products in nearly the right order by sales (rank correlation 0.88). 80% of actual results fell inside the stated ranges.
- **Products under 30 days old:** for the 112 such products, TabPFN was off by 65 units on average, against 89 for recent pace. In total it predicted about 15% more than these products actually sold.
- The range is wide because one shop order of 10 or more units can change the total a lot.

## Spec and code
`spec.json`:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "entities": ["23428"],
 "distinct_cols": ["CustomerID", "Invoice", "Country"], "mean_cols": ["Price"], "backtest": true}
```
- `python tools/frame.py spec.json --out frame`: 90,229 training rows, 1 row to predict, followed by a TabPFN regression.
- For the backtest, the same spec without `entities` was framed to `frame_all/`, giving 3,868 held-out products. TabPFN ran on it, and the scores and the 80% range came from `newprod_bt.py`, which uses `tools/answer.py`'s `ranges()`. The results are in `frame/backtest_all_products.json`.
