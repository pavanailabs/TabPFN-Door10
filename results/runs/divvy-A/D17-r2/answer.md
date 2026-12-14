# Where will casual riders start more rides than members next week (Oct 21–27, 2024)?

## Answer

**133 of the 1,413 active stations** are more likely than not to have more casual starts than member starts. The full ranked list is in `answer.json` (`value`), and every station's probability is in `frame/predictions.csv`.

The surest ones are on the lakefront and the Museum Campus:

| Station | P(casual > member) | Casual − member, same week 2023 | Casual − member, last 28 days |
|---|---|---|---|
| Shedd Aquarium | 99.7% | +164 | +1,812 |
| DuSable Lake Shore Dr & Monroe St | 99.7% | +228 | +2,917 |
| Streeter Dr & Grand Ave | 99.6% | +325 | +3,519 |
| Buckingham Fountain | 99.5% | +140 | +1,051 |
| Dusable Harbor | 99.4% | +122 | +1,257 |
| Field Museum | 99.3% | +76 | +987 |
| Adler Planetarium | 99.0% | +92 | +883 |
| Millennium Park | 98.3% | +55 | +1,467 |
| Michigan Ave & 8th St | 96.7% | +14 | +875 |
| McCormick Place | 95.5% | +54 | +838 |

After these come low-traffic stations on the South and West Sides (for example Pulaski Rd & 51st St, 94%, and Springfield Ave & 47th St, 94%). Each of these gets only a few rides a week, so one or two rides can change the result. Michigan Ave & Oak St (85%) and DuSable Lake Shore Dr & North Blvd are near the bottom of the high-volume group. Both had more member starts than casual starts in the same week last year.

## Why this is a prediction

The data ends on 2024-10-20, so "next week" means Oct 21–27, which isn't in the file yet.

## How sure

- **Backtest:** I trained the model without the last 28 days we have answers for, then had it predict the week of Sep 23–29, 2024. It got 81% of stations right. It also ranked stations well (AUC 0.84). It expected about 344 stations where casual riders lead, and there were actually 339.
- The probabilities add up to about **273 expected stations** next week, which is higher than the 133 that pass 50%. Many small stations sit around 30–50%, so some of them will flip either way. The top 10 are close to certain.
- A tie counts as "no". The forecast only covers stations used in the last 91 days. It does not include rides without a recorded start station (about 17% of rides).

## Spec (`spec.json`)

```json
{
  "data": "divvy_to_2024-10-20.csv",
  "time_col": "started_at",
  "entity": "start_station_name",
  "measure": {"agg": "sum", "expr": "(member_casual == 'casual') * 2 - 1"},
  "horizon_days": 7,
  "predict_from": "2024-10-21",
  "target": {"type": "above", "threshold": 0},
  "filter": "start_station_name.notna()",
  "origin_step_days": 28,
  "active_within_days": 91,
  "distinct_cols": ["end_station_name"],
  "static_cols": ["rideable_type"],
  "backtest": true
}
```

The measure adds +1 for each casual ride and −1 for each member ride, so "> 0" means casual riders start more rides than members. I ran `python tools/frame.py spec.json --out frame`, then TabPFN classification twice (forecast and backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 25`.
