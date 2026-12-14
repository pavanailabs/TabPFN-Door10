# Top 10 stations for casual-rider starts, 21 Oct – 3 Nov 2024

| # | Station | Forecast rides | Same 2 weeks last year | Last 28 days |
|---|---|---:|---:|---:|
| 1 | Streeter Dr & Grand Ave | ~1,450 | 1,113 | 4,834 |
| 2 | DuSable Lake Shore Dr & Monroe St | ~890 | 636 | 3,792 |
| 3 | Shedd Aquarium | ~655 | 459 | 2,207 |
| 4 | Dusable Harbor | ~555 | 419 | 1,901 |
| 5 | Millennium Park | ~545 | 402 | 2,619 |
| 6 | Michigan Ave & Oak St | ~400 | 372 | 1,995 |
| 7 | University Ave & 57th St | ~385 | 433 | 833 |
| 8 | Buckingham Fountain | ~375 | 281 | 1,253 |
| 9 | Michigan Ave & 8th St | ~365 | 317 | 1,839 |
| 10 | Wells St & Concord Ln | ~355 | 305 | 1,405 |

Streeter Dr & Grand Ave is the clear #1. Ranks 6–10 are close together and could swap places.

## Why this is a prediction
The data ends on 2024-10-20. "Will … over the next two weeks" asks about 21 Oct – 3 Nov, which has no rides in the file yet.

## How sure
- **Backtest:** I checked the last two-week window we have answers for (starting 23 Sep 2024). The method got 8 of the true top 10 stations right. Its overall station ranking closely matched the real one (rank correlation 0.92).
- **A simple rule did a bit better on the counts:** "same two weeks as last year" had a smaller average error per station (14.4 rides vs TabPFN's 16.1). For the top stations that rule gives lower numbers, shown in the "last year" column. The order would be nearly the same, except University Ave & 57th St would move up to #5. Expect the real counts to fall somewhere between last year's figures and the forecast.
- **Caveat on ranges:** the tool's 80% ranges (e.g. 986–1,430 for Streeter Dr & Grand Ave) all come out slightly *below* the forecast. That suggests the forecast is high compared with the middle of the likely range, so treat the forecast counts as upper-end estimates. The ranking is the more reliable part.
- Late October is when rides drop off fast. The last 28 days were much busier than these two weeks are likely to be.

## Spec
`spec.json`, run through `tools/frame.py` → TabPFN regression (forecast + backtest) → `tools/answer.py --top 10`:
```json
{
 "data": "divvy_to_2024-10-20.csv",
 "time_col": "started_at",
 "entity": "start_station_name",
 "measure": {"agg": "count"},
 "horizon_days": 14,
 "predict_from": "2024-10-21",
 "target": {"type": "amount"},
 "filter": "member_casual == 'casual' and start_station_name.notna()",
 "static_cols": ["rideable_type"],
 "distinct_cols": ["end_station_name"],
 "backtest": true
}
```
The full per-station forecast is in `frame/predictions.csv`.
