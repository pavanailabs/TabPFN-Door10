# Units sold on Friday 25 November 2011

**About 24,600 units** (80% range: about 23,700 to 35,200).

## Why this is a prediction
The data ends on 24 Nov 2011, so 25 November is the day after the file ends. The question says "will we sell", and that day's sales are not in the data yet.

## How sure it is
- Context: the last 28 days work out to about 24,800 units a day. The same day last year sold 17,365 units.
- Backtest: we forecast the last 8 Fridays we already have data for (30 Sep to 18 Nov). On average the forecast was off by about 5,000 units a day, or 19%. It came in low on 7 of the 8 days, and missed the 4 Nov peak by about 14,000.
- The 80% range held the real figure on 6 of those 8 days.
- **A simpler rule did a little better:** "same as last year" missed by about 4,800 a day, against 5,000 for TabPFN. That rule gives **17,365** for 25 Nov. Recent Fridays have run well above last year, so I would trust the 24,600 forecast more. Since the forecast tended to come in low, the real figure is more likely to land above it than below.

## Spec (`spec.json`, run with `tools/frame.py`, then TabPFN regression)
```json
{
  "data": "retail_to_2011-11-24.csv",
  "time_col": "InvoiceDate",
  "entity": null,
  "measure": {"agg": "sum", "column": "Quantity"},
  "horizon_days": 1,
  "predict_from": "2011-11-25",
  "target": {"type": "amount"},
  "distinct_cols": ["Invoice", "CustomerID", "StockCode"],
  "mean_cols": ["Price"],
  "backtest": true
}
```
Training used 99 past Fridays, each with its features computed only from data before that day. Results are in `frame/answer.json` and `frame/predictions.csv`.
