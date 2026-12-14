# How busy will it be?

**Expect about 120,000 rides across the whole system in the week of Oct 21–27, 2024** (TabPFN forecast: 120,450).

| | Rides |
|---|---|
| **Forecast, Oct 21–27 2024 (TabPFN)** | **120,450** |
| Last week (Oct 14–20 2024) | 120,768 |
| Same week last year | 110,044 |
| Last 28 days scaled to a week ("recent pace") | 153,466 |

In short: about as busy as last week, slightly busier than the same week in 2023, and well below the late-summer peak of about 190–210k a week. Ridership falls through autumn.

## Why this is a prediction
The question says "will" and names no period. The data ends on 2024-10-20, so I read it as the most useful forecast: **total rides system-wide over the next 7 days**. If you meant a particular station, day, or hour, ask again and I'll rerun it for that.

## How sure is it
- **The simple rule did better in the backtest.** On the last 8 weeks I could check (late Aug to mid Oct 2024), "recent pace" missed by about 24k rides a week on average, and "same as last year" by about 27k. TabPFN missed by about 68k, mostly because it guessed far too low from mid-September on (for example 61k against an actual 161k). The recent-pace figure for this week is **153,466**.
- I still give TabPFN's 120k as the headline because it fits the trend: rides fell to 120,768 last week and are still falling. The recent-pace rule averages the last 4 weeks, which were busier, so it probably runs high this time.
- **Don't trust the 80% range (137k–297k).** The tool builds it from the backtest errors, and those were all on the low side, so the range sits above the forecast and doesn't even include it. A fair working range is roughly **110k–155k**: from last year's level up to the recent pace. That range is my own judgement, not a model output.

## Spec used
```json
{
  "data": "divvy_to_2024-10-20.csv",
  "time_col": "started_at",
  "entity": null,
  "measure": {"agg": "count"},
  "horizon_days": 7,
  "predict_from": "2024-10-21",
  "target": {"type": "amount"},
  "backtest": true
}
```
Run with `python tools/frame.py spec.json --out frame`, then TabPFN regression (once for the forecast, once for the backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
