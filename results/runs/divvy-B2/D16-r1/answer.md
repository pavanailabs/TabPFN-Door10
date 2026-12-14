# Stations with no ride starts next week (Mon 2024-10-21 to Sun 2024-10-27)

**Answer:** Of the 1,614 stations that had at least one ride start in the last 91 days, **605 are forecast to have no ride starts next week**. For **373** of them the chance is at least 80%.

- **509 of the 605 are "Public Rack" locations** (for example, Public Rack - Stony Island & 95th St, Brooks Park, Cottage Grove Ave & 87th St). They get a ride only now and then.
- **96 are other stations**, mostly ones that are barely used or only used for events or certain seasons:

| Station | Chance of no rides | Rides, last 28 days | Days since last ride |
|---|---|---|---|
| Damen Ave & Walnut (Lake) St | 97% | 0 | 77 |
| Wrigley Events Parking Area | 96% | 0 | 30 |
| Weekend Night Parking Area A | 96% | 0 | 30 |
| Ewing Ave & 97th St | 95% | 0 | 35 |
| Lavergne Ave & 44th St | 95% | 0 | 73 |
| Weekend Night Parking Area B | 95% | 0 | 30 |
| S Wentworth Ave & W 111th St | 94% | 0 | 85 |
| Market Days Scooter Corral | 91% | 0 | 70 |

The full ranked list is in `answer.json` (`value`) and `frame/no_starts_predicted.csv`. Probabilities for every station are in `frame/predictions.csv`.

## Why this is a prediction
The data ends on 2024-10-20. "Next week" (2024-10-21 to 10-27) is not in the file yet, so the answer has to be a forecast.

## How sure it is
I tested the same method on the last week I could check (2024-10-14 to 10-20):
- It flagged 566 stations as "no rides". **86% of those really had none**, and it found 82% of the 594 stations that had no rides that week.
- At the 80%+ level, 95% of the flagged stations really had no rides.
- Overall it separated quiet stations from active ones well (AUC 0.95).
- A simple rule ("no rides in the past 7 days") did worse: 82% of its picks were right, and it found only 63% of the stations with no rides.

So expect about 1 in 7 stations on the 605 list to get at least one ride anyway.

**Caveats:**
- About 17% of rides in the data have no start station (mostly e-bikes and scooters), so they are not counted here.
- Stations with no rides at all in the past 91 days are not on the list. They are treated as inactive.
- TabPFN was not available in this session, so the model is scikit-learn's HistGradientBoostingClassifier instead.

## Spec / code
`spec.json`, run with `python tools/frame.py spec.json --out frame`:
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": "start_station_name",
 "measure": {"agg": "count"}, "horizon_days": 7, "predict_from": "2024-10-21",
 "target": {"type": "any"}, "origin_step_days": 7, "active_within_days": 91, "backtest": true}
```
Model: `gb.py` (HistGradientBoostingClassifier, 300 iterations, learning rate 0.05). It was trained on 121,813 station-weeks from 2023-01 to 2024-10. Results come from `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json`. The list uses stations with a no-ride chance of at least 50%.
