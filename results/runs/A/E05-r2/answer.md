# Will next week beat last week's orders?

**Probably not.** Last week (18–24 Nov 2011) had **684 orders**. The forecast for next week (25 Nov – 1 Dec) is **about 643 orders**, with an 80% range of **574 to 679**. 684 is just above the top of that range, so the chance of beating it is roughly **10–15%**.

| | Orders |
|---|---|
| Last week (18–24 Nov 2011), actual | 684 |
| Next week (25 Nov – 1 Dec), forecast | 643 (574–679) |
| Same week last year (26 Nov – 2 Dec 2010) | 669 |
| Recent pace (last 28 days ÷ 4) | 624 |

## Why this is a prediction
The data ends on 24 Nov 2011. "Next week" (25 Nov – 1 Dec) isn't in the file, so it has to be forecast. Last week's 684 is a count taken straight from the data. An order is one distinct Invoice.

## How sure
- Over the last 8 weeks we could check, the forecast missed by about 34 orders a week on average (about 6%). Its closest week was the most recent one: 681 forecast against 684 actual.
- The simple rules did worse: "same as last year" missed by 45 a week and "recent pace" by 74.
- The 80% range caught the true number in 6 of those 8 weeks, so the range may be a little too narrow.
- Orders have been climbing every week since October (505 → 640 → 668 → 684) because of the pre-Christmas peak. If that climb holds for one more week, next week could still come out ahead. That is the main risk to this "no".

## Spec used
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "nunique", "column": "Invoice"}, "horizon_days": 7, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["CustomerID", "StockCode"],
 "mean_cols": ["Price", "Quantity"], "backtest": true}
```
Run with `python tools/frame.py spec.json --out frame`, then TabPFN regression (one run for the forecast, one for the backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
