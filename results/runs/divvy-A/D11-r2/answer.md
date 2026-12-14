# Rides starting at Kingsbury St & Kinzie St, 21 Oct – 3 Nov 2024

**Answer: about 2,020 rides** (TabPFN forecast).

The "recent pace" rule (last 28 days scaled to 14 days) gives **about 2,030**. That rule beat TabPFN in the backtest, and the two numbers agree closely.

| Input | Value |
|---|---|
| Last 28 days (23 Sep – 20 Oct) | 4,065 rides |
| Recent pace for 14 days | 2,033 |
| Same 14 days last year | 1,387 |

## Why this is a prediction
The data ends on 2024-10-20. "Will … over the next two weeks" asks about 21 Oct – 3 Nov, and none of those days are in the file.

## How sure
- **Backtest:** over the 8 most recent two-week windows we could check (from mid-Aug to mid-Oct), TabPFN was off by about 450 rides on average (about 20%). It mostly came in too low during the busy late-summer weeks. On the latest window (7–20 Oct) it predicted 1,891 against 1,860 actual.
- **The simple recent-pace rule did better** in the backtest, off by about 280 rides on average. Same-as-last-year did worst, off by about 650.
- **About the range:** the tool reported an 80% range of 2,133–3,033, but that range does not include the 2,020 forecast. The two numbers don't agree, so the range shouldn't be trusted. A realistic spread is roughly ±400 rides, based on the backtest error.
- Late October is when ridership usually falls off for the season, so the true number is more likely to land below the recent pace than above it.

## Spec used
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null,
 "measure": {"agg": "count"}, "horizon_days": 14, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "filter": "start_station_name == 'Kingsbury St & Kinzie St'",
 "backtest": true}
```
Then: `python tools/frame.py spec.json --out frame` → TabPFN regression (forecast + backtest) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
