# Which stations will beat last year over Oct 21 – Nov 3, 2024?

## Answer

We expect about **766 of the 1,755 active start stations (44%)** to have more ride starts on 2024-10-21 to 2024-11-03 than on the same 14 days of 2023. **756 stations** have a probability above 50%. The full ranked list is in `frame/predictions.csv`.

**Near-certain: stations that are new or were renamed.** 241 of the 756 had no rides under that name in the window last year, so almost any ride beats last year. Top of the list (all ~96–99%):

| Station | Prob. | Same 2 wks 2023 | Last 28 days |
|---|---|---|---|
| Kilbourn Ave & Belden Ave | 0.99 | 0 | 68 |
| Leavitt St/North Ave | 0.98 | 0 | 284 |
| Grace St & Cicero Ave | 0.98 | 0 | 45 |
| Cicero Ave & Wrightwood Ave | 0.98 | 0 | 54 |
| Wells St & Randolph St | 0.96 | 0 | 1,374 |

**Established stations most likely to grow** (at least 200 rides in the window last year). 195 of the 298 such stations are more likely than not to beat 2023:

| Station | Prob. | Same 2 wks 2023 | Last 28 days |
|---|---|---|---|
| Seeley Ave & Roscoe St | 0.84 | 208 | 653 |
| Larrabee St & Division St | 0.83 | 216 | 1,143 |
| Morgan St & Lake St* | 0.83 | 393 | 1,386 |
| Sheffield Ave & Kingsbury St | 0.82 | 468 | 1,427 |
| Canal St & Madison St | 0.82 | 834 | 3,196 |
| Field Museum | 0.80 | 250 | 1,485 |
| Damen Ave & Pierce Ave | 0.78 | 658 | 2,057 |
| Halsted St & Fulton St | 0.78 | 661 | 2,445 |

The busiest stations are closer to even odds. Streeter Dr & Grand Ave is at 0.53, University Ave & 57th St at 0.43 and Ellis Ave & 60th St at 0.37.

## Why this is a prediction

The data ends on 2024-10-20. "Next two weeks" means 2024-10-21 to 2024-11-03, and none of those days are in the file.

## How sure

- **Backtest:** we held out the last two-week window we could check (starting 2024-09-23) and predicted it the same way. The model separated growers from non-growers well (AUC 0.87) and was right for 77% of stations. It expected 792 growers, and the real number was 697, so it ran slightly optimistic. Treat the ~766 figure as an upper-leaning estimate.
- **Caveat:** stations are matched by name. Where a station was renamed, its "last year" count shows as 0, which makes it look certain to grow.
- TabPFN does not report which inputs it relied on. The table columns are shown for context only.

## Method

Each row is one station at one start date. The features are ride starts over the last 7, 28, 91 and 365 days, the same window last year and the window before it, active days, days since the first and last ride, season, and the number of distinct end stations. The model is a TabPFN classifier trained on 22 past start dates spaced 28 days apart.

`spec.json`:
```json
{
 "data": "divvy_to_2024-10-20.csv",
 "time_col": "started_at",
 "entity": "start_station_name",
 "measure": {"agg": "count"},
 "horizon_days": 14,
 "predict_from": "2024-10-21",
 "target": {"type": "above_last_year"},
 "distinct_cols": ["end_station_name"],
 "backtest": true
}
```
Commands: `python tools/frame.py spec.json --out frame`, then TabPFN fit and predict (main and backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 25`.
