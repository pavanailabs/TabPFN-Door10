# How many orders should we expect next week?

**About 643 orders** between 25 Nov and 1 Dec 2011. The 80% range is about **572 to 693**.

| | Orders |
|---|---|
| Forecast, 25 Nov to 1 Dec 2011 | **643** (572 to 693) |
| Same week last year | 669 |
| Recent pace (last 28 days ÷ 4) | 624 |
| Last full week (18 to 24 Nov) | 684 |

## Why this is a prediction
The data ends on 2011-11-24. "Next week" means 25 Nov to 1 Dec, which isn't in the file yet, so the number has to be forecast. An "order" here is one distinct invoice number, counted across all countries.

## How sure is it
- **Backtest:** I tested the method on the last 8 weeks we already have answers for. On average it was off by about **39 orders a week**, or about 7%.
- **Simple rules:** the method did better than "same as last year" (off by about 45 a week) and "recent pace" (off by about 74 a week).
- **Range:** the 80% range contained the real number in 6 of those 8 weeks.
- **Possible low bias:** orders have been rising fast into the Christmas peak (684 last week). In the backtest the forecast was too low in two of the three most recent weeks (by about 47 and 51 orders), and it was only about 10 low on the latest one. So the true number may land in the upper half of the range.

## Spec used
`spec.json`, run with `python tools/frame.py spec.json --out frame`, then TabPFN regression (one fit for the forecast, one for the backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`:

```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "nunique", "column": "Invoice"}, "horizon_days": 7, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["CustomerID", "StockCode", "Country"], "mean_cols": ["Price"],
 "backtest": true}
```
