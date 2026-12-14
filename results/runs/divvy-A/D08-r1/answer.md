# Rides from 21 Oct to 3 Nov 2024

**Forecast: about 265,000 rides** (TabPFN).
The 80% range is 293,000–513,000, and the point estimate falls below it, so the forecast isn't consistent with itself.
The simple "recent pace" rule did better in the backtest and gives **about 307,000**.

**Context**
| | Rides |
|---|---|
| Last 7 days (14–20 Oct) | 120,768 (×2 ≈ 241,500) |
| Last 28 days | 613,864 |
| Recent pace (last 28 days scaled to 14) | 306,932 |
| Same 14 days in 2023 | 201,952 |

## Why a prediction
The data ends on 20 Oct 2024, and the whole 14-day window comes after that. The rides aren't in the file yet.

## How sure
- Backtest over 8 two-week windows (mid-Aug to mid-Oct 2024): TabPFN was off by about 108,000 rides on average (31%). It also under-forecast every time, by more each week as autumn went on.
- Over the same windows, "same as last year" was off by about 54,000 on average and "recent pace" by about 44,000. **Recent pace was the best method.**
- Rides fall steadily through autumn, so the real figure is probably below recent pace. Something around 240,000–300,000 is plausible.

## Spec
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null,
 "measure": {"agg": "count"}, "horizon_days": 14, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "backtest": true}
```
`python tools/frame.py spec.json --out frame` → TabPFN regression (forecast + backtest) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`
