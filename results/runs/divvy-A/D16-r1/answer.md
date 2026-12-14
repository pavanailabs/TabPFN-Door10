# Which stations will have no ride starts next week (Mon 21 – Sun 27 Oct 2024)?

**About 733 of the 1,755 stations that had a ride start in the past year are more likely than not to have none next week.** 500 of them have at least an 80% chance of no starts. Adding up all the probabilities, the tool expects about **692** stations to have no ride starts.

Most of the list is low-traffic places:
- **619** are "Public Rack" locations, which usually get about one ride a month.
- **141** have had no ride start for more than 3 months. They look closed or retired.

Most certain (≥98%), all with no starts in the last 28 days:

| Station | P(no start) | Same week last year | Days since last start |
|---|---|---|---|
| Noble St & Milwaukee Ave (Temp) | 99.9% | 128 | 341 |
| Clark St & Randolph St | 99.8% | 274 | 271 |
| Museum of Science and Industry | 99.7% | 103 | 159 |
| N Sheffield Ave & W Wellington Ave | 99.6% | 33 | 167 |
| Hampden Ct & Diversey Ave | 99.6% | 76 | 114 |
| W Oakdale Ave & N Broadway | 99.5% | 62 | 114 |
| MTV Hubbard St | 99.5% | 38 | 165 |

Some stations had a ride recently but are still flagged at about 90%. These are mostly Public Racks with exactly one start in the last 28 days, e.g. Public Rack – Lotus Ave & Harrison St and Public Rack – Wolcott Ave & 56th St.

Full list with probabilities: `frame/no_start_stations.csv`. All 1,755 scores: `frame/predictions.csv`.

## Why this is a prediction
The question says "will" and "next week". Next week is 21–27 Oct 2024, and the data ends on 20 Oct 2024, so the answer isn't in the file yet.

## How sure
Backtest on the last week we can check (14–20 Oct):
- The tool flagged 705 stations as "no starts", and **621 of those (88%) really had none**.
- It found 621 of the 724 stations that actually had no starts (86%).
- AUC was 0.96.

It is less reliable for stations that were ridden in the last 28 days: 298 of the 365 it flagged were right (82%). Treat the 426 stations with a probability between 20% and 80% as a coin flip.

The tool only scores stations that had a ride start in the past year. Rides with no start station are left out, which is about 17% of rows.

## Spec
`spec.json` → `python tools/frame.py spec.json --out frame`. TabPFN classification ran twice, once for the forecast and once for the backtest. Then `python tools/answer.py ... --backtest ...` and `python zero.py`, which picks stations with P(no start) ≥ 0.5 and scores the backtest.

```json
{"entity": "start_station_name", "measure": {"agg": "count"}, "horizon_days": 7,
 "predict_from": "2024-10-21", "target": {"type": "any"}, "origin_step_days": 7,
 "filter": "start_station_name == start_station_name",
 "distinct_cols": ["rideable_type", "end_station_name"], "static_cols": ["member_casual"],
 "backtest": true}
```
