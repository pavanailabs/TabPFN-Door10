# Which stations will beat last year's ride starts over the next two weeks?

**Window:** Mon 2024-10-21 to Sun 2024-11-03 (14 days), compared with the same 14-day window a year earlier.

## Answer

**712 of the 1,755 active stations** are more likely than not to get more ride starts than in the same two weeks last year. Their probabilities add up to about 733 expected stations. The full ranked list is in `answer.json` (`value`), and every station's probability is in `frame/predictions.csv`.

Read the list in two groups:

- **232 of the 712 had zero starts in that window last year.** These are new or renamed stations, so beating last year is nearly automatic for them. They make up the top of the ranking: Kilbourn Ave & Belden Ave, Leavitt St/North Ave, Noble St & Milwaukee Ave, and others. Some are probably renamed versions of old stations, for example "Wells St & Randolph St" had 1,374 starts in the last 28 days.
- **Busy stations with real growth.** Of the 391 stations that had 100 or more starts in that window last year, 220 are likely to beat it. The strongest of these:

| Station | P(beat last year) | Same 2 weeks last year | Last 28 days |
|---|---|---|---|
| Leavitt St & Lawrence Ave | 87% | 111 | 441 |
| Lincoln Ave & Byron St | 87% | 154 | 561 |
| Wentworth Ave & Cermak Rd* | 81% | 137 | 699 |
| Racine Ave & 15th St | 81% | 111 | 406 |
| Larrabee St & Division St | 81% | 216 | 1,143 |
| Kedzie Ave & Palmer Ct | 81% | 128 | 439 |
| Canal St & Madison St | 80% | 834 | 3,196 |
| Shore Dr & 55th St | 79% | 381 | 1,286 |
| Seeley Ave & Roscoe St | 79% | 208 | 653 |
| Morgan St & Lake St* | 78% | 393 | 1,386 |

## Why this is a prediction

The data ends on 2024-10-20. "Will" and "next two weeks" point to 2024-10-21 to 11-03, which is not in the file yet, so the ride counts have to be forecast.

## How sure

- **Backtest:** we ran the same method on the last two-week window we could check, starting 2024-09-23. It ranked stations well: given one station that beat last year and one that didn't, it put the right one higher 87% of the time (AUC 0.87). With a 50% cut-off it called 77% of stations correctly.
- **Count:** it slightly overestimated how many stations would beat last year, expecting about 795 when 697 actually did. The 712 figure here may also run a little high.
- Treat stations at 50–65% as toss-ups. Stations above 80% are fairly safe calls.

## Method

Each station's ride starts were counted from `started_at`, keyed by `start_station_name`. Rides with no station (about 17%) are left out. TabPFN classification was trained on 22 past 14-day windows, each starting 28 days apart.

`spec.json`:
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": "start_station_name",
 "measure": {"agg": "count"}, "horizon_days": 14, "predict_from": "2024-10-21",
 "target": {"type": "above_last_year"}, "static_cols": ["member_casual", "rideable_type"],
 "backtest": true}
```

Steps: `python tools/frame.py spec.json --out frame`, then TabPFN fit and predict for the main tables and the backtest tables, then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 20`. The yes list is the stations with probability ≥ 0.5.
