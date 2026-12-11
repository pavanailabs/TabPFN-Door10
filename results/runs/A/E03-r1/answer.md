# November 2011 orders

**About 2,771 orders** (80% range roughly 2,701 to 2,807).

- Already placed, Nov 1–24 (from the data): **2,255**
- Forecast, Nov 25–30: **~516** (80% range 446–552)

For comparison, November 2010 had 2,719 orders.

## Why it's a prediction
The data ends on 2011-11-24. The first 24 days of November are counted directly. The last 6 days are not in the file yet, so they are forecast.

## How sure
- In a backtest on the last 8 weekly 6-day windows we could check, the forecast was off by about 31 orders per window on average (about 7%). That beat two simple rules: "same as last year" was off by 39 and "recent pace" by 50.
- The 80% range contained the real figure in 6 of those 8 windows. Treat the range as a bit narrower than it should be.
- Context: same window last year = 528 orders; the last 28 days scaled to 6 days = 535.

## Code / spec
Observed part (`observed.py`):
```python
import pandas as pd
d = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
n = d[d.InvoiceDate >= '2011-11-01']
print(n.Invoice.nunique())   # 2255
```
Forecast part (`spec.json` → `tools/frame.py` → TabPFN regression → `tools/answer.py`):
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "nunique", "column": "Invoice"}, "horizon_days": 6, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["CustomerID", "StockCode"], "backtest": true}
```
