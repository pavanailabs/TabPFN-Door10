# Units in the next 14 days (25 Nov – 8 Dec 2011)

**Forecast: about 297,000 units** (80% range 274,000 – 380,000).

For comparison:
- Same 14 days last year: 280,029 units
- Last 28 days scaled to 14 days ("recent pace"): 347,061 units

## Why this is a prediction
The data ends on 2011-11-24. "Next 14 days" means 25 Nov – 8 Dec, which is not in the file yet.

## How sure it is
- I tested the model on the last 8 two-week windows I could check (Sep–Nov 2011). On average it missed by about 47,000 units, or 15%. Its 80% range held the true figure in 6 of 8 windows.
- It came in **low on the three most recent windows** (e.g. 285k forecast vs 382k actual for 4–17 Nov), because it did not keep up with the pre-Christmas rise. So the true total is more likely to be above 297k than below it.
- Both simple rules did better in that test: "same as last year" missed by 39k on average and "recent pace" by 40k. Given the current rise, **~347,000 (recent pace) is a reasonable upper-leaning alternative**.
- Note: TabPFN wasn't available in this session. The forecast comes from a scikit-learn gradient boosting model trained on the same tables, with only 98 training rows.

## Spec / code
`spec.json`:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["Invoice", "CustomerID", "StockCode"], "mean_cols": ["Price"], "backtest": true}
```
Run: `python tools/frame.py spec.json --out frame` → `python -I fit_gb.py frame` (HistGradientBoostingRegressor, averaged over 5 seeds) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`
