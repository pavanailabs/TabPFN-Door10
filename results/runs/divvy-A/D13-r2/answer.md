# Top 10 stations for casual-rider starts, 21 Oct – 3 Nov 2024

| # | Station | Predicted rides | 80% range | Same 2 weeks last year | Last 28 days |
|---|---|---|---|---|---|
| 1 | Streeter Dr & Grand Ave | 1,452 | 986–1,430 | 1,113 | 4,834 |
| 2 | DuSable Lake Shore Dr & Monroe St | 889 | 604–875 | 636 | 3,792 |
| 3 | Shedd Aquarium | 655 | 444–644 | 459 | 2,207 |
| 4 | Dusable Harbor | 553 | 375–544 | 419 | 1,901 |
| 5 | Millennium Park | 544 | 369–536 | 402 | 2,619 |
| 6 | Michigan Ave & Oak St | 399 | 271–393 | 372 | 1,995 |
| 7 | University Ave & 57th St | 384 | 261–378 | 433 | 833 |
| 8 | Buckingham Fountain | 375 | 255–369 | 281 | 1,253 |
| 9 | Michigan Ave & 8th St | 365 | 248–360 | 317 | 1,839 |
| 10 | Wells St & Concord Ln | 356 | 241–350 | 305 | 1,405 |

Across all stations, casual riders are forecast to start about 54,000 rides in the window. That is well below the recent pace, as you'd expect for late-autumn Chicago.

## Why this is a prediction
The data ends on 2024-10-20. "Will" and "next two weeks" point to 2024-10-21 through 2024-11-03, and none of that window is in the file.

## How sure
- **Backtest:** I re-ran the method on the last two-week window the data can check (from 2024-09-23). It got **8 of the true top 10** stations, and its full station ranking was very close to the real one (rank correlation 0.92). On average it was off by about 16 rides per station.
- **A simpler rule did slightly better on raw counts.** "Same as the same two weeks last year" was off by about 14 rides per station on average, against TabPFN's 16. The "Same 2 weeks last year" column shows that rule's numbers. Both methods put the same lakefront and downtown stations at the top. The biggest difference is University Ave & 57th St: last year's figure would rank it 4th, while TabPFN ranks it 7th.
- For the top stations, the point forecast (a mean) sits slightly above the upper end of its 80% range. The predicted distributions are skewed, so the mean lands above the 90th percentile. The range is the better guide to a typical outcome. TabPFN's forecasts run about 30% above last year's numbers.

## Spec used (`spec.json`)
```json
{
 "data": "divvy_to_2024-10-20.csv",
 "time_col": "started_at",
 "entity": "start_station_name",
 "measure": {"agg": "count"},
 "horizon_days": 14,
 "predict_from": "2024-10-21",
 "target": {"type": "amount"},
 "filter": "member_casual == 'casual'",
 "distinct_cols": ["end_station_name"],
 "static_cols": ["rideable_type"],
 "backtest": true
}
```
Pipeline: `tools/frame.py spec.json --out frame` → TabPFN regression (forecast + backtest) → `tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 10`. Full per-station forecasts are in `frame/predictions.csv`.
