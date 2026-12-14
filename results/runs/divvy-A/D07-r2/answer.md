# Rides starting 21–27 October 2024

**About 120,000 rides** (TabPFN forecast: 120,450).

| Context | Rides |
|---|---|
| Last week in the data (14–20 Oct 2024) | 120,768 |
| Same week last year | 110,044 |
| Last 28 days, scaled to 7 days ("recent pace") | 153,466 |
| **TabPFN forecast** | **120,450** |

## Why this is a prediction
The question says "will start next week", and 21–27 Oct 2024 comes after the last date in the file (2024-10-20). Those rides are not in the data yet.

## How sure we are: not very
- **The 80% range is unreliable.** It came out as 137,000–297,000, which does not even include the forecast. Treat it as unreliable.
- **Backtest:** on the 8 latest weeks we could check (26 Aug – 20 Oct), TabPFN was off by 68,000 rides a week on average (39% error). It undercounted badly from mid-September on. For example, for 7–13 Oct it forecast 61,000 and the real count was 161,000.
- **Simpler rules did better in the backtest.** "Recent pace" was off by 24,000 a week and "same week last year" by 27,000. "Recent pace" was the best of the three and gives **153,466**. Rides are falling into autumn, so that figure is probably high. Last week (120,768) and the same week last year (110,044) point to a figure around 110,000–125,000. TabPFN's 120,450 is in that band.

## Spec
`spec.json`:
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null,
 "measure": {"agg": "count"}, "horizon_days": 7, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "backtest": true}
```
Run with: `python tools/frame.py spec.json --out frame`, then TabPFN regression (main + backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
