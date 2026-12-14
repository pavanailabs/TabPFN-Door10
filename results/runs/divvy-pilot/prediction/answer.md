# Top 10 stations by ride starts, 23 Sep – 6 Oct 2024 (forecast)

| # | Station | Forecast | 80% range | Same 2 weeks last year | Last 28 days |
|---|---|---|---|---|---|
| 1 | Streeter Dr & Grand Ave | 4,128 | 3,806 – 5,027 | 2,684 | 8,864 |
| 2 | DuSable Lake Shore Dr & Monroe St | 2,898 | 2,672 – 3,529 | 2,279 | 5,876 |
| 3 | Michigan Ave & Oak St | 2,580 | 2,379 – 3,142 | 1,845 | 5,517 |
| 4 | DuSable Lake Shore Dr & North Blvd | 2,552 | 2,353 – 3,108 | 1,646 | 5,526 |
| 5 | Kingsbury St & Kinzie St | 2,520 | 2,323 – 3,068 | 1,753 | 4,933 |
| 6 | Millennium Park | 2,245 | 2,070 – 2,734 | 1,638 | 4,947 |
| 7 | Clark St & Elm St | 2,192 | 2,021 – 2,669 | 1,783 | 4,343 |
| 8 | Clinton St & Washington Blvd | 2,129 | 1,963 – 2,593 | 1,607 | 3,944 |
| 9 | Clinton St & Madison St | 2,090 | 1,927 – 2,545 | 1,493 | 4,111 |
| 10 | Wells St & Concord Ln | 2,021 | 1,863 – 2,461 | 1,706 | 4,066 |

Streeter Dr & Grand Ave is clearly first. Places 3–5 and 7–10 are close, and their ranges overlap, so the order within those groups could change. Wells St & Elm St (forecast ~1,876) is the next station outside the top 10.

## Why this is a prediction
The data ends on 2024-09-22. The question says "will" and "next two weeks", which means 2024-09-23 to 2024-10-06. That window is not in the file, so it has to be forecast.

## How sure
- **Backtest:** I re-ran the method on the last two-week window the data can check (from 2024-08-26). 9 of its top 10 stations were in the true top 10. Its ranking of all stations matched the actual ranking closely (rank correlation 0.95). On average it was off by about 19 rides per station. The 80% ranges contained the true count 80% of the time.
- **Simple rule did slightly better:** the "recent pace" rule takes each station's last 28 days and halves it. In the backtest it was off by about 17 rides per station, against TabPFN's 19. For this question it picks **the same 10 stations**, only in a slightly different order: North Blvd is 3rd and Millennium Park 5th. Its count for Streeter Dr & Grand Ave is 4,432.
- **Caveat:** usage falls in autumn. The forecasts are already below the recent pace and well above last year's figures. Rides with no recorded start station (16.7% of rows, mostly e-bikes and scooters) are not counted.

## Spec (`spec.json`)
```json
{"data": "divvy_to_2024-09-22.csv", "time_col": "started_at", "entity": "start_station_name",
 "measure": {"agg": "count"}, "horizon_days": 14, "predict_from": "2024-09-23",
 "target": {"type": "amount"}, "backtest": true}
```
Run: `python tools/frame.py spec.json --out frame` → TabPFN regression (forecast + backtest) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 10`. Forecasts for all 1,739 stations are in `frame/predictions.csv`.
