# Top 10 stations for casual riders, Oct 21 – Nov 3, 2024

| # | Station | Forecast (80% range) | Same 2 weeks in 2023 | Last 28 days |
|---|---|---|---|---|
| 1 | DuSable Lake Shore Dr & Monroe St | ~1,550 (1,020–1,640) | 636 | 3,792 |
| 2 | Millennium Park | ~1,460 (960–1,540) | 402 | 2,619 |
| 3 | Dusable Harbor | ~1,460 (960–1,540) | 419 | 1,901 |
| 4 | Shedd Aquarium | ~1,460 (960–1,540) | 459 | 2,207 |
| 5 | Streeter Dr & Grand Ave | ~1,360 (900–1,440) | 1,113 | 4,834 |
| 6 | Michigan Ave & 8th St | ~490 (320–520) | 317 | 1,839 |
| 7 | Wells St & Concord Ln | ~470 (310–490) | 305 | 1,405 |
| 8 | Adler Planetarium | ~450 (300–480) | 308 | 1,347 |
| 9 | Michigan Ave & Oak St | ~440 (290–460) | 372 | 1,995 |
| 10 | Buckingham Fountain | ~420 (280–450) | 281 | 1,253 |

The five lakefront stations at the top are clearly ahead of the rest. Places 6–10 are close together, so their order could change. Theater on the Lake (~410) and DuSable Lake Shore Dr & North Blvd (~410) are just outside the top 10.

## Why this is a prediction
The data ends on 2024-10-20. "Will" and "next two weeks" point to Oct 21 – Nov 3, 2024, which isn't in the file yet.

## How sure it is
- TabPFN wasn't available in this session, so I used a scikit-learn gradient boosting model (Poisson loss). It was trained on 4-week snapshots of every station's casual-ride history, starting in 2023.
- **Backtest** (the last two weeks I could check, Sep 23 – Oct 6, 2024): it got **8 of the true top 10**, and its ranking of all stations was strongly correlated with what happened (Spearman 0.92).
- Simply copying last year's counts for the same two weeks also got 8 of 10 right. It had a slightly smaller average error per station in that backtest (14.4 rides vs 16.4). So the model is not clearly better than "same as last year" here.
- I also tried a second version of the model (fitted on log counts). It picked the same top 5 and 8 of the same top 10, and scored the same in the backtest. The counts are less certain than the ranking. Lakefront ridership falls quickly in late October, and the second version put the top stations nearer 1,000–1,100 rides.

## Spec and code
`spec.json`:
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": "start_station_name",
 "measure": {"agg": "count"}, "horizon_days": 14, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "filter": "member_casual == 'casual'",
 "static_cols": ["rideable_type"], "backtest": true}
```
```
python tools/frame.py spec.json --out frame
python model.py frame            # HistGradientBoostingRegressor(loss="poisson") -> frame/preds.json, frame/bt_preds.json
python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 10
```
