# Rides starting at Kingsbury St & Kinzie St, 21 Oct – 3 Nov 2024

**Answer: about 1,740 rides** (80% range: about 1,510 to 2,280).

| Context | Rides |
|---|---|
| Same two weeks last year (2023) | 1,387 |
| Last 28 days (23 Sep – 20 Oct 2024) | 4,065 |
| Recent pace scaled to 14 days | 2,033 |
| **Forecast** | **1,742** |

## Why this is a prediction
The data ends on 2024-10-20. The question asks about the next two weeks (2024-10-21 to 2024-11-03), and the file has no rides for those dates yet.

## How sure it is
- I used a scikit-learn gradient boosting model, not TabPFN, because TabPFN wasn't available in this session. It was trained on 89 weekly snapshots of this station's history, and it predicts the window as a multiple of the recent pace.
- In a backtest on the last 8 two-week windows (Aug to Oct 2024) the forecasts were off by about 300 rides on average, roughly 13%. The true value fell inside the 80% range in 6 of 8 windows.
- **A simple rule did slightly better:** taking the last 28 days and halving it ("recent pace") was off by about 283 rides on average. That rule gives about **2,030** for this window. The model forecasts less because ridership usually drops from October into November, and the same window last year was much lower (1,387). Take ~1,750–2,050 as a reasonable range.

## Spec and code
`spec.json`:
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null,
 "measure": {"agg": "count"}, "horizon_days": 14, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "filter": "start_station_name == 'Kingsbury St & Kinzie St'",
 "backtest": true}
```
Run:
```
python tools/frame.py spec.json --out frame
python scripts/fit.py          # GradientBoostingRegressor(n_estimators=200, max_depth=2, lr=0.05, subsample=0.8)
python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1
```
