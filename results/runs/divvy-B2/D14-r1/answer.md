# Stations likely to have at least 100 ride starts next week (Oct 21–27, 2024)

**304 stations** are likely (probability of 50% or more) to have at least 100 ride starts next week.
Adding up the probabilities gives about **306** such stations.
The full ranked list with a probability for each of the 1614 active stations is in `frame/predictions.csv`. The list of names is in `answer.json` → `value`.

Top 20 (the first several hundred are close to certain; they are sorted by probability, then by rides in the last 28 days):

| # | Station | Probability | Rides, last 28 days | Rides, same week 2023 |
|---|---|---|---|---|
| 1 | Peoria St & Jackson Blvd | 100% | 1999 | 354 |
| 2 | Larrabee St & Webster Ave | 100% | 1871 | 344 |
| 3 | Wells St & Evergreen Ave | 100% | 1834 | 320 |
| 4 | Clark St & Newport St | 100% | 1825 | 391 |
| 5 | St. Clair St & Erie St | 100% | 1805 | 438 |
| 6 | Clark St & Drummond Pl | 100% | 1738 | 380 |
| 7 | Pine Grove Ave & Waveland Ave | 100% | 1693 | 372 |
| 8 | Halsted St & Wrightwood Ave | 100% | 1614 | 390 |
| 9 | Franklin St & Lake St | 100% | 1515 | 313 |
| 10 | Orleans St & Merchandise Mart Plaza | 100% | 2279 | 408 |
| 11 | Clinton St & Lake St | 100% | 2162 | 444 |
| 12 | Green St & Madison St | 100% | 2160 | 370 |
| 13 | Clark St & Wrightwood Ave | 100% | 2110 | 381 |
| 14 | Halsted St & Clybourn Ave | 100% | 2077 | 419 |
| 15 | Broadway & Waveland Ave | 100% | 1973 | 381 |
| 16 | Broadway & Cornelia Ave | 100% | 1918 | 361 |
| 17 | Dearborn St & Monroe St | 100% | 1844 | 377 |
| 18 | Cityfront Plaza Dr & Pioneer Ct | 100% | 1761 | 267 |
| 19 | Larrabee St & Kingsbury St | 100% | 2081 | 448 |
| 20 | Michigan Ave & Washington St | 100% | 2549 | 456 |

Borderline stations (20–80%), which could go either way:

| Station | Probability | Rides, last 28 days | Rides, same week 2023 |
|---|---|---|---|
| Blackstone Ave & Hyde Park Blvd | 78% | 606 | 118 |
| Dearborn St & Van Buren St | 77% | 602 | 127 |
| Lincoln Ave & Byron St | 77% | 561 | 77 |
| Damen Ave & Charleston St | 75% | 557 | 132 |
| Wilton Ave & Diversey Pkwy* | 74% | 610 | 14 |
| California Ave & Cortez St | 74% | 554 | 108 |
| Damen Ave & Grand Ave | 71% | 562 | 107 |
| State St & 35th St | 70% | 569 | 151 |
| Wolcott (Ravenswood) Ave & Montrose Ave | 67% | 555 | 118 |
| Ashland Ave & Grand Ave | 65% | 564 | 91 |
| Damen Ave & Lake St | 61% | 476 | 0 |
| Ravenswood Ave & Irving Park Rd | 59% | 525 | 127 |
| Blue Island Ave & 18th St | 58% | 592 | 82 |
| Larrabee St & Menomonee St | 58% | 566 | 116 |
| Lincoln Ave & Belle Plaine Ave | 56% | 536 | 94 |
| Halsted St & 18th St | 51% | 566 | 97 |
| Western Ave & Division St | 50% | 478 | 117 |
| Spaulding Ave & Armitage Ave | 50% | 540 | 104 |
| California Ave & Francis Pl | 48% | 463 | 96 |
| Leavitt St & Chicago Ave | 45% | 496 | 112 |
| Calumet Ave & 21st St | 45% | 660 | 70 |
| Leavitt St & North Ave | 45% | 456 | 164 |
| Stave St & Armitage Ave | 42% | 520 | 118 |
| Cannon Dr & Fullerton Ave | 40% | 506 | 66 |
| Ashland Ave & Wrightwood Ave | 39% | 518 | 104 |
| Logan Blvd & Elston Ave | 38% | 460 | 136 |
| Damen Ave & Wellington Ave | 38% | 548 | 78 |
| Emerald Ave & 31st St | 35% | 522 | 142 |
| Humboldt Blvd & Armitage Ave | 35% | 491 | 103 |
| Racine Ave & Washington Blvd | 33% | 490 | 129 |
| Artesian Ave & Hubbard St | 29% | 469 | 120 |
| Sedgwick St & Schiller St | 28% | 501 | 88 |
| Paulina St & Montrose Ave | 27% | 463 | 131 |
| Morgan Ave & 14th Pl | 26% | 540 | 103 |
| Damen Ave & Clybourn Ave | 25% | 474 | 79 |
| Kedzie Ave & Palmer Ct | 24% | 439 | 59 |
| Wentworth Ave & Cermak Rd | 23% | 517 | 62 |

## Why this is a prediction
The data ends on 2024-10-20, so "next week" (Oct 21–27) is not in the file yet. That is why the answer is a forecast.

## How sure
- I ran the same method on the last week we can check (Oct 14–20). It flagged about 333 stations, and 310 actually reached 100. It labelled 98.4% of the 1624 stations correctly (AUC 0.999).
- Most stations are far above or far below 100 rides a week. The uncertain ones are the borderline stations listed above.
- Note: the weekly ride count drops as Chicago heads into late fall. Weather next week can push the borderline stations either way.
- TabPFN was not available in this session, so the model is a scikit-learn gradient-boosting classifier trained on the same table (0 TabPFN calls).

## Method
`spec.json` → `python tools/frame.py spec.json --out frame` (one row per station per weekly origin, using features from before that origin; the label is whether the station had more than 99 starts in the next 7 days).
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": "start_station_name",
 "measure": {"agg": "count"}, "horizon_days": 7, "predict_from": "2024-10-21",
 "target": {"type": "above", "threshold": 99}, "origin_step_days": 7, "active_within_days": 91,
 "distinct_cols": ["end_station_name"], "backtest": true}
```
Then `python fit_gb.py frame` (HistGradientBoostingClassifier, used for both the real run and the backtest) and
`python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 400`.
