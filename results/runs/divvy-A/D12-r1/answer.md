# Top 10 stations by ride starts, Oct 21 – Nov 3, 2024 (forecast)

| # | Station | Forecast | 80% range | Same 2 weeks last year | Last 28 days |
|---|---|---:|---:|---:|---:|
| 1 | Streeter Dr & Grand Ave | 1,884 | 1,481–1,906 | 1,618 | 6,149 |
| 2 | DuSable Lake Shore Dr & Monroe St | 1,523 | 1,197–1,541 | 851 | 4,667 |
| 3 | University Ave & 57th St | 1,486 | 1,168–1,504 | 1,666 | 3,472 |
| 4 | Kingsbury St & Kinzie St | 1,411 | 1,109–1,427 | 1,387 | 4,065 |
| 5 | Clinton St & Madison St | 1,333 | 1,047–1,348 | 1,180 | 3,686 |
| 6 | Clark St & Elm St | 1,329 | 1,045–1,345 | 1,226 | 3,698 |
| 7 | Ellis Ave & 60th St | 1,293 | 1,016–1,308 | 1,519 | 3,489 |
| 8 | Clinton St & Washington Blvd | 1,267 | 996–1,282 | 1,417 | 3,360 |
| 9 | Wells St & Concord Ln | 1,232 | 968–1,246 | 1,168 | 3,523 |
| 10 | Millennium Park | 1,224 | 962–1,239 | 716 | 3,771 |

Streeter Dr & Grand Ave is a clear #1. Stations 5–10 are separated by only about 100 rides, so their order could change.

## Why this is a prediction
The data ends on 2024-10-20. The "next two weeks" are Oct 21 – Nov 3, 2024, which is not in the file. Rides with no start station (about 17% of rows, mostly e-bikes) are left out.

## How sure is it
- **Backtest:** We hid the last two-week window that has known results (Sep 23 – Oct 6) and predicted it. **8 of the predicted top 10 were in the actual top 10.** The overall station ranking matched closely (rank correlation 0.94). The typical error was about 25 rides per station.
- TabPFN did better than two simple rules: "same as last year" was off by about 28 rides per station and "recent pace" by about 30.
- About 80% of the actual values fell inside the 80% ranges in the backtest. The forecasts sit near the top of their ranges, so the model sees more risk of fewer rides than of more. That fits late-autumn weather.

## Spec used
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at",
 "entity": "start_station_name", "measure": {"agg": "count"},
 "horizon_days": 14, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "filter": "start_station_name.notna()",
 "distinct_cols": ["end_station_name"], "backtest": true}
```
`python tools/frame.py spec.json --out frame` → TabPFN regression (forecast + backtest) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 10`. Forecasts for every station are in `frame/predictions.csv`.
