# Revenue forecast, 25 Nov – 8 Dec 2011

**Answer: about £617,000** in total revenue over the 14 days.
The simple rule "same as last year" gives **£610,000**, and it did better in the backtest.

| Input | Value |
|---|---|
| TabPFN forecast | £616,963 |
| 80% range (TabPFN) | £521,835 – £606,958 |
| Same 14 days last year (26 Nov – 9 Dec 2010) | £610,156 |
| Last 28 days, scaled to 14 days | £666,310 |

## Why this is a prediction
The data ends on 24 Nov 2011 and the question asks about 25 Nov – 8 Dec 2011. None of those days are in the file.

## How sure
- We tested the method on 8 past two-week windows (late Sep to mid Nov 2011). On average TabPFN was off by about £50k, or 9%. It usually guessed too high.
- "Same as last year" was off by about £37k on average, so it beat TabPFN. "Recent pace" was off by about £97k.
- The 80% range contained the true value in 6 of the 8 test windows. This time the point forecast sits slightly above its own 80% range, which means the forecast spread is lopsided. A realistic expectation is roughly **£520k – £670k**, with £610k–£620k most likely.

## Spec used (`spec.json`)
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "sum", "expr": "Quantity * Price"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["Invoice", "CustomerID", "StockCode"], "backtest": true}
```
Then: `python tools/frame.py spec.json --out frame`, TabPFN regression (forecast and backtest), and `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
