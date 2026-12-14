# Top 10 start stations, 21 Oct – 3 Nov 2024 (forecast)

| # | Station | Forecast starts | 80% range | Same 2 weeks last year | Last 28 days |
|---|---|---:|---|---:|---:|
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

Streeter Dr & Grand Ave is clearly first. Places 5–10 are only about 100 rides apart, so their order could easily change.

## Why this is a prediction
The data ends on 2024-10-20. "Will" and "next two weeks" refer to 2024-10-21 to 2024-11-03, a period the file doesn't contain yet.

## How sure
- **Backtest:** I ran the same method on the last two weeks I could check (starting 2024-09-23). It got **8 of the true top 10** stations. Its station ranking matched the real one closely (rank correlation 0.94), and it was off by about 25 rides per station on average.
- It beat both simple rules: "same as last year" was off by 27.6 rides per station and "last 28 days' pace" by 29.6.
- The 80% ranges covered the real value for 80% of stations in the backtest. For these top stations, though, the forecast sits near the top of its range. The risk is mostly that a station gets fewer rides than forecast, not more.
- Every forecast is well below the recent pace (about 60% of it). That fits ridership falling as November gets close.

## Method
I counted rides by `start_station_name` (rides with no start station left out). For each station I built a table of features: ride counts over the last 7, 28, 91 and 365 days, the same window last year, number of distinct end stations, and the time of year. TabPFN (regression) was trained on 22 past four-week origins. Full results are in `frame/predictions.csv`.

`spec.json`:
```json
{
 "data": "divvy_to_2024-10-20.csv",
 "time_col": "started_at",
 "entity": "start_station_name",
 "measure": {"agg": "count"},
 "horizon_days": 14,
 "predict_from": "2024-10-21",
 "target": {"type": "amount"},
 "filter": "start_station_name.notna()",
 "distinct_cols": ["end_station_name"],
 "backtest": true
}
```
Commands: `python tools/frame.py spec.json --out frame` → TabPFN fit and predict (one run for the real question, one for the backtest) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 10`
