# Rides starting 21–27 October 2024

**Forecast: about 120,000 rides** (TabPFN: 120,450).

| Context | Rides |
|---|---|
| Last week (14–20 Oct 2024) | 120,768 |
| Same week last year | 110,044 |
| Last 28 days scaled to 7 days ("recent pace") | 153,466 |

## Why this is a prediction
The data ends on 2024-10-20. The question asks about 21–27 October, which comes after that date, so the answer isn't in the file and has to be forecast.

## How sure is it
- **Low confidence.** We tested the method on the last 8 weeks we already have results for. TabPFN was off by about 68,000 rides a week on average (about 40%), and it kept forecasting too low through September and October.
- Two simple rules did better on those same weeks: "recent pace" was off by about 24,000 on average and "same week last year" by about 27,000. Recent pace gives **~153,000**. But ridership has been falling quickly into late October (last week was 120,768), so recent pace is probably too high this time.
- The reported 80% range (137k–297k) doesn't contain the point forecast. That's a problem with the range calculation, so don't rely on it. A realistic range is about **110,000–140,000**: from last year's level up to a slight rebound on last week.

## Method
Data was framed as one row per week, with history features, then given to TabPFN regression. A second backtest run held out the last 8 weeks.

`spec.json`:
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null,
 "measure": {"agg": "count"}, "horizon_days": 7, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "backtest": true}
```
Commands run: `python tools/frame.py spec.json --out frame`, then TabPFN fit and predict (×2), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
