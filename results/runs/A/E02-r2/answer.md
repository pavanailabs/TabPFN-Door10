# Units sold on Friday 25 November 2011

**About 24,600 units** (80% range: about 23,700 to 35,200).

For context:
- Recent pace (last 28 days = 694,122 units, scaled to one day): about 24,800 units
- The same Friday last year (26 Nov 2010): 17,365 units

## Why this is a prediction
The data ends on 24 Nov 2011. The question asks about 25 Nov 2011, the day after, so that day's sales are not in the file yet.

## How sure is it
I tested the method on the last 8 Fridays we have data for (30 Sep to 18 Nov 2011):
- It was off by about 5,000 units per day on average, roughly 19% of a day's sales.
- It **guessed too low on 7 of the 8 days**. The worst miss was 4 Nov: it predicted 21,100 and the actual was 35,100. That is why the range stretches much further above the forecast than below it.
- The true figure fell inside the 80% range on 6 of the 8 days.
- The simple rule "same day last year" did a bit better in that test, off by about 4,800 per day on average. For 25 Nov it would give **17,365 units**. That looks low next to this autumn's Fridays, which ran between 18,000 and 35,000 units. Use it as a second opinion; I would plan around about 25,000.

## Spec used (`spec.json`)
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
Steps run: `python tools/frame.py spec.json --out frame`, then a TabPFN regression for the forecast and one for the backtest, then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
