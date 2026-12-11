# Units sold on 25 November 2011

**About 23,100 units** (80% range: about 20,600 to 29,100).

## Why this is a prediction
The data ends on 24 Nov 2011. 25 Nov is the next day, so its sales are not in the file yet.

## How sure we are
- Context: the last 28 days averaged about 24,800 units a day. The same Friday last year (26 Nov 2010) had 17,365 units.
- Backtest on the last 8 Fridays (30 Sep to 18 Nov 2011): on average the model was off by about 3,800 units a day (about 14%). Its 80% range caught 6 of the 8 actual days. The worst miss was 4 Nov, which had 35,119 units against a forecast of 23,241.
- The model beat both simple rules. "Same as last year" was off by about 4,800 units a day on average. "Recent pace" was off by about 5,800.
- TabPFN was not available, so a scikit-learn gradient-boosting model was used on the same table.

## Spec and code
`spec.json`:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 1, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["Invoice", "CustomerID", "StockCode"], "backtest": true}
```
Model: `GradientBoostingRegressor(n_estimators=200, max_depth=2, learning_rate=0.05, subsample=0.8, loss="huber")`. It was trained on 99 weekly Friday origins (target = that day's units ÷ recent daily pace), then scored with `tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json`.
