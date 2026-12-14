# Stations likely to beat last year, Oct 21 – Nov 3, 2024

## Answer
**767 of 1,755 active stations** are more likely than not to get more ride starts in the next two weeks (Oct 21 – Nov 3, 2024) than in the same 14 days of 2023. Adding up the probabilities gives about **804 stations** expected. 350 stations have a probability above 80%. The full ranked list is in `frame/predictions.csv`, and the ids are in `answer.json` → `value`.

- **New or renamed stations (250 of the 767)** had **0 rides in that window last year**, so any ride at all beats last year. They top the list at about 99% (e.g. Noble St & Milwaukee Ave, Wells St & Randolph St, Griffin Museum of Science and Industry).
- **Established stations** (100 or more starts in that window last year): 253 of 391 are predicted to beat last year. The most likely:

| Station | Prob. | Same 2 weeks 2023 | Last 28 days |
|---|---|---|---|
| Wentworth Ave & Cermak Rd | 0.93 | 119 | 517 |
| Kedzie Ave & Palmer Ct | 0.93 | 128 | 439 |
| Leavitt St & Lawrence Ave | 0.93 | 111 | 441 |
| Cannon Dr & Fullerton Ave | 0.93 | 103 | 506 |
| Burnham Harbor | 0.93 | 177 | 1,423 |
| Mies van der Rohe Way & Chestnut St | 0.92 | 421 | 1,555 |
| Halsted St & Fulton St | 0.91 | 661 | 2,445 |
| Wabash Ave & Wacker Pl | 0.91 | 454 | 1,550 |
| DuSable Lake Shore Dr & Monroe St | 0.91 | 851 | 4,667 |
| Theater on the Lake | 0.90 | 451 | 2,347 |

## Why this is a prediction
The data ends on 2024-10-20. The question asks about the next two weeks ("will", "next two weeks"), which is 2024-10-21 to 2024-11-03. Those rides are not in the file yet.

## How sure
I tested the method on the most recent two weeks the data already covers (Sep 23 – Oct 6, 2024):
- It sorted stations well: AUC 0.86. That means if you pick one station that beat last year and one that didn't, the model gives the higher score to the right one 86% of the time.
- It got about 77% of stations right on the yes/no call.
- It expected about 815 stations to beat last year; 697 actually did. So it leans a bit optimistic, and the 767 figure may be somewhat high.

**Caveat:** TabPFN was not available in this session, so I used a scikit-learn gradient-boosting model instead (`tabpfn_calls: 0`).

## Spec and code
`spec.json`:
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": "start_station_name",
 "measure": {"agg": "count"}, "horizon_days": 14, "predict_from": "2024-10-21",
 "target": {"type": "above_last_year"}, "distinct_cols": ["end_station_name"], "backtest": true}
```
Steps: `python tools/frame.py spec.json --out frame`, then `python -I scripts/fit.py` (HistGradientBoostingClassifier, run on both the real tables and the backtest tables), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 20`.
