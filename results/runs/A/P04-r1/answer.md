# RABBIT NIGHT LIGHT: expected units, 25 Nov – 1 Dec 2011

**About 2,160 units** (TabPFN forecast: 2,163) for StockCode 23084, all countries.

Context:
| | Units |
|---|---|
| Last 7 days (18–24 Nov) | 2,152 |
| Last 28 days | 12,830 (≈3,200/week) |
| Same week last year | 0 (product launched May 2011) |

## Why this is a prediction
The data ends on 2011-11-24, so "tomorrow" is 2011-11-25. The week 25 Nov – 1 Dec is not in the file yet.

## How sure
- **Backtest:** for the week 18–24 Nov, the model predicted 2,290 units. Actual sales were 2,152, so it was about 6% off. That beat the simple rules. "Same as last year" would have said 0. "Recent pace" was off by about 1,470 units.
- **This backtest is only one week**, so it is weak evidence.
- **Range:** the model's 80% range came out as a single point (2,032), which can't be right, so don't rely on it. Recent weeks have swung between about 2,150 and 5,600 units because a few large wholesale orders drive the totals. A realistic outcome is somewhere around 1,500 to 4,000 units.

## Spec (`spec.json`, run with `tools/frame.py` → TabPFN regression → `tools/answer.py`)
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 7, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "entities": ["23084"], "origin_step_days": 7,
 "distinct_cols": ["CustomerID", "Invoice"], "mean_cols": ["Price"], "backtest": true}
```
