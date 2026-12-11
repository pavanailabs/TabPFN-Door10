# Revenue forecast, 25 Nov to 8 Dec 2011

**About £730,000** (80% range: £614,000 to £786,000).

For context:
- Same 14 days last year (26 Nov to 9 Dec 2010): £610,156
- Last 28 days, scaled to 14 days: £666,310

**Note:** in the backtest, the simple rule "same as last year" did better than the model. It gives **about £610,000**, at the bottom of the model's range.

## Why this is a prediction
The data ends on 24 Nov 2011. The window you asked about starts the next day, so its revenue is not in the file yet.

## How sure it is
- I tested the method on the 8 latest two-week windows I could check (starting 23 Sep to 11 Nov 2011). Its forecasts were off by about £66,000 per window, or 11% of revenue.
- Over those same windows, "same as last year" was off by only about £37,000. "Recent pace" was off by about £97,000.
- The 80% range contained the real figure in 6 of the 8 test windows.

## Method
TabPFN was not available in this session. I used a scikit-learn gradient boosting model on the same tables instead. It has one row per weekly start date, and the target is the 14-day revenue divided by the recent pace.

`spec.json`:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "sum", "expr": "Quantity * Price"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["Invoice", "CustomerID", "StockCode"], "mean_cols": ["Price"],
 "backtest": true}
```

Commands:
```
python tools/frame.py spec.json --out frame
python -I scripts/fit.py frame      # HistGradientBoostingRegressor(max_iter=200, lr=0.05, max_depth=3, min_samples_leaf=5)
python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1
```
