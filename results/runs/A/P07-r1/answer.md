# Revenue forecast for 25 Nov to 8 Dec 2011

**Answer:** Total revenue for 25 Nov to 8 Dec 2011 should be about **611,000**. The 80% range is **553,000 to 644,000**.

For context:
- The same 14 days last year brought in 610,156.
- The last 28 days brought in 1,332,620. At that pace, 14 days would be about 666,310.

## Why this is a prediction
The data ends on 24 Nov 2011. The whole window (14 days) comes after that date, so its revenue is not in the file yet.

## How sure it is
- We checked the method on the 8 most recent two-week windows we already have the results for. On average it missed by about 30,000, which is about 5% of the actual total.
- The true value fell inside the 80% range in 6 of those 8 windows.
- TabPFN beat both simple rules in that check:
  - "same as last year" missed by about 37,000 on average.
  - "recent pace" missed by about 97,000 on average.
- Late November to early December is the seasonal peak, so the result could still surprise in either direction.

## Spec used (`spec.json`, run with `tools/frame.py`, then TabPFN regression, then `tools/answer.py`)
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "sum", "expr": "Quantity * Price"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["Invoice", "CustomerID", "StockCode"], "mean_cols": ["Price"], "backtest": true}
```
