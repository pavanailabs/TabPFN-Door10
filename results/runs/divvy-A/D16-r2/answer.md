# Stations with no ride starts next week (Oct 21–27, 2024)

**About 567 of the 1,614 stations used in the last 91 days are expected to have no ride starts next week.**
**362 of them are at least 80% likely to have none**, and 167 are at least 90% likely.
Almost all of them are "Public Rack" locations, event or parking corrals (Weekend Night Parking Areas A–D,
Wrigley Events Parking Area, Market Days Scooter Corral) and stations that have had no rides for 4 weeks or more.

| Station | Chance of no starts | Starts in last 28 days | Days since last start |
|---|---|---|---|
| Damen Ave & Walnut (Lake) St | 99% | 0 | 77 |
| Lowell Ave & Armitage | 98% | 0 | 71 |
| Weekend Night Parking Area B | 97% | 0 | 30 |
| Public Rack - Roswell B. Mason Elementary School | 97% | 0 | 88 |
| Weekend Night Parking Area A | 97% | 0 | 30 |
| Wrigley Events Parking Area | 97% | 0 | 30 |
| Market Days Scooter Corral | 97% | 0 | 70 |
| Public Rack - Homewood Ave & Monterey Ave | 97% | 0 | 83 |
| Public Rack - Stony Island & 95th St | 97% | 0 | 81 |
| Public Rack - New England Ave & Irving Park Rd | 97% | 0 | 73 |

The full list is in `frame/no_start_stations.csv` (all stations with at least a 50% chance of no starts), and `answer.json` lists all 362 stations at 80% or more.

## Why this is a prediction
The data ends on 2024-10-20. "Next week" (Oct 21–27) isn't in the file, so the answer has to be forecast.

## How sure
I checked the method on the last week we can verify (Oct 14–20):
- Of the 330 stations it gave at least an 80% chance of no starts, **311 really had none (94%)**.
- Of the 103 stations it gave at least 90%, 102 had none.
- It caught 311 of the 594 stations that actually had no starts. Many quiet stations fall between 50% and 80%, so the 362-station list is a safe core, not a complete list.
- It also ranks stations well overall: AUC 0.95.

Stations that hadn't been used in the 91 days before Oct 21 aren't included at all. They are almost certainly idle too.

## Method
TabPFN classification: one row per station per weekly start date going back to Jan 2023. The label is whether the station had at least one ride start in the next 7 days. The features include ride starts in the last 7, 28, 91 and 365 days, the same week last year, days since the last ride start and distinct end stations.

`spec.json`:
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": "start_station_name",
 "measure": {"agg": "count"}, "horizon_days": 7, "predict_from": "2024-10-21",
 "target": {"type": "any"}, "origin_step_days": 7, "active_within_days": 91,
 "distinct_cols": ["end_station_name"], "backtest": true}
```
Then: `python tools/frame.py spec.json --out frame` → TabPFN fit/predict (real + backtest) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json` → `python no_start.py`.
