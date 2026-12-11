# How many orders next week?

**About 645 orders** for 25 Nov to 1 Dec 2011, with an 80% range of about **569 to 669**.

For context:
- Same week last year: 669 orders
- Last 28 days: 2,497 orders, which works out to about 624 a week

## Why this is a prediction
The data ends on 2011-11-24. "Next week" (2011-11-25 to 2011-12-01) is not in the file yet, so the number has to be forecast. An order is one distinct Invoice, counted across all countries.

## How sure is it
- We tested the method on the last 8 weeks we already have results for. It missed by about 37 orders a week on average, roughly 7%.
- For the most recent week it forecast 688 orders and the actual was 684.
- The true number fell inside the 80% range in 6 of those 8 weeks.
- TabPFN beat both simple rules in that test. "Same as last year" missed by about 45 orders a week and "recent pace" by about 74.
- In October it tended to forecast too high. In November it was close.

## Spec used
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "nunique", "column": "Invoice"}, "horizon_days": 7, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["CustomerID", "StockCode"], "backtest": true}
```
Run with `python tools/frame.py spec.json --out frame`, then TabPFN regression (forecast plus backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
