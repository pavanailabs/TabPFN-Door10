# Will we have more rides next week than last week?

**Probably slightly more, but it's close to a coin flip.**

| | Rides |
|---|---|
| Last week, Oct 14–20 (actual) | **120,768** |
| Next week, Oct 21–27 (TabPFN forecast) | **~124,600** (+3%) |
| Same week last year (Oct 23–29, 2023) | 110,044 |
| Recent pace (last 28 days ÷ 4) | 153,466 |

Two things pull in opposite directions:
- **Last week was unusually low.** It fell 25% from the week before (161,278), which is a much sharper drop than the usual seasonal slide. That points to a bounce back.
- **Ridership is falling for the season.** Last year the same week dropped 9% from the week before (120,830 → 110,044).

## Why this is a prediction
The data ends on Sun 2024-10-20, so next week isn't in the file. Last week's total is a lookup, and next week's total is a forecast.

## How sure is it
- **Low confidence.** The +3% gap is much smaller than the model's error.
- **TabPFN did poorly in the backtest.** Over the last 8 weeks we could check, it was off by about 65,500 rides a week (38%), and it guessed too low every time.
- **Simple rules did better.** "Recent pace" was off by 24,000 a week and "same as last year" by 26,800, so both beat TabPFN. Recent pace says 153,466 (yes, more). A seasonal reading of last year says about 110,000 (no, fewer).
- **Don't trust the reported 80% range.** It came out as 143k–285k, which doesn't even contain the 124.6k forecast, so it's unreliable here.

Overall the evidence leans slightly toward "more", mostly because last week looks like an unusual dip. Treat it as a weak yes.

## Spec used
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null,
 "measure": {"agg": "count"}, "horizon_days": 7, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "distinct_cols": ["start_station_name"], "backtest": true}
```
Weekly counts (lookup): `pd.read_csv(..., usecols=['started_at'], parse_dates=['started_at']).set_index('started_at').resample('W-SUN').size()`
Then `python tools/frame.py spec.json --out frame`, a TabPFN regression fit and predict (one run for the real question, one for the backtest), and `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
