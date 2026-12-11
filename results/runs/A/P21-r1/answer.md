# Will revenue in the next two weeks beat the same two weeks last year?

**Probably yes, but only slightly more likely than not: a 62% chance.**

- Window: 25 Nov – 8 Dec 2011 (14 days), against 25 Nov – 8 Dec 2010.
- Figure to beat: **610,155.50** in revenue for those 14 days last year.
- Recent pace: 1,332,620 over the last 28 days, or about 666,000 per two weeks. The last 7 days (317,881) work out to about 636,000 per two weeks. Both are above last year's figure.

## Why this is a prediction
The data ends on 2011-11-24. The question says "will" and "next two weeks", and that period is not in the file yet, so the answer has to be forecast.

## How sure
- TabPFN gives a 62% chance of beating last year, so 38% that it won't.
- I tested the method on the 8 most recent weekly two-week windows that already have results. It got **4 of 8 right**, which is no better than a coin flip, and its probabilities were not well calibrated (Brier score 0.26).
- So treat this as a weak "yes". The clearest support is the simple comparison above: the current pace is running about 4–9% ahead of last year's figure.

## Spec used (`spec.json`)
```json
{
 "data": "retail_to_2011-11-24.csv",
 "time_col": "InvoiceDate",
 "entity": null,
 "measure": {"agg": "sum", "expr": "Quantity * Price"},
 "horizon_days": 14,
 "predict_from": "2011-11-25",
 "target": {"type": "above_last_year"},
 "distinct_cols": ["Invoice", "CustomerID", "StockCode"],
 "mean_cols": ["Price", "Quantity"],
 "backtest": true
}
```
Pipeline: `python tools/frame.py spec.json --out frame`, then TabPFN classification (98 training rows, one per weekly start date since Jan 2010, plus a backtest run), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
