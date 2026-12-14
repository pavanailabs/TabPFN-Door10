# Stations where casual riders will out-start members, week of Mon 21 – Sun 27 Oct 2024

## Answer

**155 stations** are more likely than not (probability > 50%) to have more casual-rider starts than member starts next week. The sum of all probabilities is about 283 stations, so expect more than 155. Many small stations sit near a coin flip, and some of those will tip toward casual riders.

The nearly certain ones are the lakefront and tourist stations:

| Station | Probability | Last 28 days: casual − member starts | Same week last year: casual − member |
|---|---|---|---|
| DuSable Lake Shore Dr & Monroe St | 99.9% | +2,917 | +228 |
| Shedd Aquarium | 99.9% | +1,812 | +164 |
| Streeter Dr & Grand Ave | 99.9% | +3,519 | +325 |
| Dusable Harbor | 99.8% | +1,257 | +122 |
| Adler Planetarium | 99.7% | +883 | +92 |
| Field Museum | 99.7% | +987 | +76 |
| Buckingham Fountain | 99.6% | +1,051 | +140 |
| Millennium Park | 99.6% | +1,467 | +55 |
| Michigan Ave & 8th St | 98.9% | +875 | +14 |
| Streeter Dr/Grand Ave | 98.6% | +285 | 0 |
| Michigan Ave & Oak St | 96.5% | +709 | −36 |
| McCormick Place | 95.7% | +838 | +54 |
| Montrose Harbor, Wells St & 19th St, Griffin Museum of Science and Industry | 91% | | |
| DuSable Lake Shore Dr & North Blvd, Theater on the Lake, Michigan Ave & Ida B Wells Dr, Cannon Dr & Fullerton Ave | 84–88% | | |

The rest of the list is mostly low-traffic neighbourhood stations, many with only a handful of rides a week. The full ranked list is in `answer.json` (`value`). Every station's probability is in `frame/predictions.csv`.

## Why this is a prediction

The data ends on 2024-10-20. "Next week" (21–27 Oct) is not in the file yet, so the split between casual and member riders has to be forecast.

## How sure it is

- Backtest on the last week we can check (14–20 Oct): the model picked the right side for **87% of stations**. It ranked stations well (AUC 0.89) and expected 303 casual-majority stations against an actual 282.
- The big lakefront stations are safe calls. The low-volume stations are close to a coin flip, because a few rides either way decide them.
- Caveats:
  - A tie counts as "no".
  - Rides with no start station (about 17%) are left out.
  - The station filter kept only stations that had at least one casual-majority day in the past year. Stations that always lean toward members were not scored, and they would almost certainly be "no" anyway.

## Method

Each station-week is one row. The measure is casual starts minus member starts. The target is whether that number is above 0 over the 7 days. TabPFN classification was trained on weekly windows from 2023-01 to 2024-10, plus one backtest run.

`spec.json`:
```json
{
  "data": "divvy_to_2024-10-20.csv",
  "time_col": "started_at",
  "entity": "start_station_name",
  "measure": {"agg": "sum", "expr": "(member_casual == \"casual\") * 2 - 1"},
  "horizon_days": 7,
  "predict_from": "2024-10-21",
  "target": {"type": "above", "threshold": 0},
  "origin_step_days": 7,
  "distinct_cols": ["rideable_type"],
  "backtest": true
}
```
Commands: `python tools/frame.py spec.json --out frame` → TabPFN fit/predict (real + `bt_`) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 30`.
