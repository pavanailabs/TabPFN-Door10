# Will next week have more rides than last week?

**Probably yes, but only just. Treat it as close to a coin flip that leans yes.**

| | Rides |
|---|---|
| Last week (Oct 14–20, actual) | **120,768** |
| Next week (Oct 21–27), TabPFN forecast | **~124,600** (+3%) |
| Next week, "recent pace" rule (best in backtest) | 153,500 |
| Next week, "same as last year" rule | 110,044 |
| Same two weeks in 2023 | 120,830 → 110,044 (−9%) |

Two things point in opposite directions:
- Last week fell sharply: 161,278 → 120,768 (−25%). That looks like a one-off dip, and next week could recover from it.
- Rides normally keep falling through late October. Last year the same week fell 9%.

## Why this is a prediction
The data ends on Sun 2024-10-20. "Next week" (Oct 21–27) isn't in the file yet, so it has to be forecast. Last week's number comes straight from the data.

## How sure
- The forecast is only 3% above last week, and TabPFN's typical miss in the backtest was about 65,000 rides a week (38%). That is far bigger than the gap.
- In the backtest (the last 8 weeks, which we can check), TabPFN guessed too low every week, often by half. Both simple rules did much better: recent pace missed by about 24,000 a week on average, and same-as-last-year by about 27,000.
- The 80% range (143k–285k) doesn't even contain the 124.6k point forecast, which is another sign the model is unsettled here.
- Bottom line: 2 of 3 methods say yes, but none of them is precise enough to call this confidently.

## Spec used
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null,
 "measure": {"agg": "count"}, "horizon_days": 7, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "distinct_cols": ["start_station_name"], "backtest": true}
```
Weekly counts were checked with pandas: `pd.to_datetime(df.started_at).dt.to_period('W-SUN').value_counts()`.
Then `python tools/frame.py spec.json --out frame` → TabPFN regression (forecast + backtest) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
