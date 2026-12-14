# Top 10 stations by ride starts, 21 Oct – 3 Nov 2024

| # | Station | Forecast | 80% range | Same 2 weeks in 2023 | Last 28 days |
|---|---|---|---|---|---|
| 1 | DuSable Lake Shore Dr & Monroe St | 1,766 | 1,352–1,810 | 851 | 4,667 |
| 2 | Streeter Dr & Grand Ave | 1,758 | 1,347–1,802 | 1,618 | 6,149 |
| 3 | University Ave & 57th St | 1,616 | 1,238–1,656 | 1,666 | 3,472 |
| 4 | Clark St & Elm St | 1,462 | 1,120–1,499 | 1,226 | 3,698 |
| 5 | Kingsbury St & Kinzie St | 1,462 | 1,120–1,499 | 1,387 | 4,065 |
| 6 | Ellis Ave & 60th St | 1,461 | 1,119–1,498 | 1,519 | 3,489 |
| 7 | Millennium Park | 1,431 | 1,096–1,467 | 716 | 3,771 |
| 8 | Clinton St & Madison St | 1,429 | 1,094–1,465 | 1,180 | 3,686 |
| 9 | Wells St & Concord Ln | 1,336 | 1,023–1,370 | 1,168 | 3,523 |
| 10 | Clinton St & Washington Blvd | 1,293 | 990–1,325 | 1,417 | 3,360 |

Places 4–8 are within about 35 rides of each other, so their order is close to a tie. Places 1 and 2 are also nearly tied.

## Why this is a prediction
The data ends on 2024-10-20. "Will" and "next two weeks" point to 21 Oct – 3 Nov 2024, which is not in the file yet.

## How sure it is
- TabPFN was not available in this session, so a scikit-learn gradient boosting model made the forecast instead. It was trained on 4-week snapshots of every station's history.
- **Backtest:** I checked the method on the last two-week window that is in the data (from 23 Sep 2024). It got 6 of the true top 10 stations. Its ranking of all stations was very close to the real one (rank correlation 0.94). On average it was off by about 27 rides per station, or about 18% of the total.
- It did slightly better than two simple rules: "same as last year" was off by 27.6 rides on average and "recent pace" by 29.6.
- The forecasts are well below the recent pace. That is expected because ridership falls in late autumn. Tourist and lakefront stations (Streeter, Millennium Park, DuSable) depend most on the weather.

## Spec and code
`spec.json`:
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": "start_station_name",
 "measure": {"agg": "count"}, "horizon_days": 14, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "filter": "start_station_name.notna()",
 "distinct_cols": ["rideable_type"], "static_cols": ["member_casual"], "backtest": true}
```
Commands:
```
python tools/frame.py spec.json --out frame
python -I scripts/gbm.py      # HistGradientBoostingRegressor on log1p(rides) -> frame/preds.json, frame/bt_preds.json
python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 10
```
