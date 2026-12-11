# Rabbit Night Light (23084): expected units, 25 Nov to 1 Dec 2011

**Answer: about 1,960 units (TabPFN forecast).** The simple "recent pace" rule says **about 3,210 units**, and that rule did better than TabPFN in the backtest. A realistic expectation is **roughly 2,000 to 3,200 units**, with the higher figure more likely if the current run of sales continues.

## Why this is a prediction
The data ends on 2011-11-24. The week asked about (2011-11-25 to 2011-12-01) is after that date, so the sales are not in the file yet.

## How sure it is
- **This forecast is uncertain.** The product first sold only 199 days ago and took off suddenly in late October. Last year has no matching week to compare with.
- Weekly units over the last five weeks: 3,804, 3,549, 2,946, 4,183, 2,152 (last 28 days: 12,830).
- **Backtest:** I checked the last week that can be scored, starting 28 Oct. TabPFN predicted 345 units and the actual was 3,549, so it was far too low. The recent-pace rule was closer, with an error of 2,499 units. "Same as last year" missed by the full 3,549.
- TabPFN's forecast for this week is below every one of the last five weeks, so it probably undershoots again.
- There is no 80% range: the server returned only a single number, so the range columns in `frame/predictions.csv` are not meaningful.

## Spec used (`spec.json`)
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 7, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "entities": ["23084"], "distinct_cols": ["CustomerID", "Invoice"],
 "mean_cols": ["Price"], "backtest": true}
```
Run with `python tools/frame.py spec.json --out frame`, TabPFN regression (main and backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
