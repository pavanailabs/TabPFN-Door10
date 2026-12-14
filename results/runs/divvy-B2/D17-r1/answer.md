# Stations where casual riders will out-start members, week of 21–27 Oct 2024

## Answer
**146 stations** are more likely than not to have more casual than member starts next week. Full list with probabilities: `frame/predictions.csv`, and as a list in `answer.json`.

Near-certain (≈99%), the lakefront, tourist and museum stations:

| Station | Probability | Net casual − member, last 28 days | Same week last year |
|---|---|---|---|
| Shedd Aquarium | 99.8% | +1,812 | +164 |
| Streeter Dr & Grand Ave | 99.8% | +3,519 | +325 |
| DuSable Lake Shore Dr & Monroe St | 99.8% | +2,917 | +228 |
| Dusable Harbor | 99.8% | +1,257 | +122 |
| Field Museum | 99.8% | +987 | +76 |
| Millennium Park | 99.8% | +1,467 | +55 |
| Buckingham Fountain | 99.8% | +1,051 | +140 |
| Adler Planetarium | 99.4% | +883 | +92 |
| Michigan Ave & 8th St | 99.0% | +875 | +14 |
| Michigan Ave & Oak St | 98.0% | +709 | −36 |
| McCormick Place | 97.5% | +838 | +54 |

After those come Michigan Ave & Ida B Wells, Theater on the Lake, DuSable LSD & North Blvd, Wells St & 19th, Montrose Harbor, Wentworth & Cermak and Griffin Museum, all between 90% and 95%. 25 stations are at 80% or higher. The rest of the 146 are mostly low-traffic stations on the South and West Sides, where a few rides decide the result, so they are closer to a coin flip (50–80%).

## Why this is a prediction
The data ends on 2024-10-20. "Next week" (21–27 Oct) is not in the file yet.

## How sure
- I checked the method on the last week I could test (14–20 Oct). It expected 281 stations to be casual-majority, and 277 did, so the overall count is well calibrated. Ranking quality: AUC 0.86.
- Of the stations it called "yes" (over 50%), 71% were right (105 of 148). It missed about 60% of the true "yes" stations, almost all of them low-volume stations that change week to week.
- A simple rule ("casual-majority last week") was right only 46% of the time (141 of 304) but caught more of the true "yes" stations. The model's list is more precise; the simple rule is more complete.
- Summing the probabilities gives about 259 stations expected to be casual-majority in total. The 146 listed are the ones over 50%.
- Note: TabPFN was not available, so I used a scikit-learn gradient-boosting classifier on the same framed tables.

## Method
Each row is one station and one week (weekly origins from Jan 2023 to Oct 2024). The measure is casual starts minus member starts. The label is whether that is above 0 in the next 7 days. Features: net totals over the last 7, 28, 91 and 365 days, the same week last year, activity days, and season.

`spec.json`:
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": "start_station_name",
 "measure": {"agg": "sum", "expr": "(member_casual == 'casual') * 2 - 1"},
 "horizon_days": 7, "predict_from": "2024-10-21",
 "target": {"type": "above", "threshold": 0},
 "active_within_days": 91, "origin_step_days": 7, "backtest": true}
```
Run: `python tools/frame.py spec.json --out frame` → `python fit.py frame` (HistGradientBoostingClassifier) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 30`.
