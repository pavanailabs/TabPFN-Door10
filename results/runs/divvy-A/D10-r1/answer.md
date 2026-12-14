# Rides starting at Streeter Dr & Grand Ave, next week (Oct 21–27, 2024)

**Forecast: about 1,060 rides** (80% range: 995 to 1,590).

Context:

| | Rides |
|---|---|
| Same week last year (Oct 2023) | 791 |
| Last week (Oct 14–20, 2024) | 1,316 |
| Last 28 days | 6,149 (about 1,537/week) |
| **TabPFN forecast** | **1,061** |
| Recent-pace rule (last 28 days ÷ 4) | 1,537 |

## Why a prediction
The data ends Sunday 2024-10-20. "Next week" is Oct 21–27, which is after the last date in the file, so the answer isn't in the data yet.

## How sure
- Backtest on the last 8 weeks we can check: TabPFN was off by about 330 rides a week on average (about 18%). The true number fell inside its 80% range 6 times out of 8.
- **The simple "recent pace" rule did better** (off by about 278 a week). It says about **1,540**. "Same as last year" did worse (off by about 436).
- TabPFN came in too low in each of the last 4 backtest weeks, by 330 to 760 rides. The model expects the usual autumn drop, but this fall the drop has been slower than that. Treat 1,060 as the low side. **Somewhere between 1,060 and 1,540 is the realistic range, and roughly 1,300 is a fair single number.**

## Spec (`spec.json`)
```json
{
  "data": "divvy_to_2024-10-20.csv",
  "time_col": "started_at",
  "entity": null,
  "measure": {"agg": "count"},
  "horizon_days": 7,
  "predict_from": "2024-10-21",
  "target": {"type": "amount"},
  "filter": "start_station_name == 'Streeter Dr & Grand Ave'",
  "distinct_cols": ["rideable_type"],
  "backtest": true
}
```
Run with `python tools/frame.py spec.json --out frame`, then TabPFN regression (one fit for the forecast, one for the backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
