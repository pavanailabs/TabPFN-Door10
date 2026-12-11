# RABBIT NIGHT LIGHT (23084): expected units, 25 Nov to 1 Dec 2011

**About 2,200 units.** A plausible range is about 1,100 to 3,200.

Recent context (weekly units, weeks ending Thursday):

| Week ending | Units |
|---|---|
| 27 Oct | 3,804 |
| 3 Nov | 3,549 |
| 10 Nov | 2,946 |
| 17 Nov | 4,183 |
| 24 Nov | 2,152 |

- Last 28 days: 12,830 units. That is a recent pace of about 3,200 a week.
- Same week last year: 0. The product first sold on 10 May 2011, so it has no Christmas history.
- Sales are lumpy. Single wholesale orders of 900 to 2,400 units move a week by a lot.

## Why this is a prediction
The data ends on 24 Nov 2011. The week asked about (25 Nov to 1 Dec) is not in the file yet.

## How sure it is
Not very sure. TabPFN was not available, so I used scikit-learn gradient boosting on tables built by `tools/frame.py`. I trained it on all products, with weekly origins.
- **Level model** (predicts units directly): **1,134**. It probably runs low, because few products in training sell at this volume.
- **Pace model** (predicts the week as a multiple of the last-28-day pace): **3,219**, which is about "the same pace as the last month".
- **Backtest** (week of 18 to 24 Nov, actual 2,152): the level model said 1,139 (off by 1,013), the pace model 3,737 (off by 1,585), and plain "recent pace" 3,620 (off by 1,468). That is a single week, so it does not show which model is better.
- The two models fall on either side of the backtest actual, so I report their average, about 2,200. Last week's 2,152 was also about that. The tool's 80% ranges came out empty because there is only one backtest row, so the 1,100 to 3,200 range is simply the spread between the two models.

## Spec and code
`spec.json` (the pace run adds `"scale": "recent"`; output in `frame2/`):
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 7, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "entities": ["23084"], "distinct_cols": ["CustomerID", "Invoice"],
 "mean_cols": ["Price"], "origin_step_days": 7, "backtest": true}
```
Model: `scripts/gbm.py` (HistGradientBoostingRegressor; Poisson loss for the level run, squared error for the pace run), then `python tools/answer.py <dir> <dir>/preds.json --backtest <dir>/bt_preds.json --top 1`.
