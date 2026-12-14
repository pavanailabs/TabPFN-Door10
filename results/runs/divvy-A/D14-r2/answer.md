# Stations likely to have 100+ ride starts next week (Oct 21–27, 2024)

**313 stations** have a better-than-even chance (over 50%) of at least 100 ride starts next week. **251** of them are near-certain (over 90%). The model expects about **305** stations to actually reach 100. That figure is a little lower than 313 because about 36 stations sit close to the line, between 30% and 70%.

Top of the list (all over 99%):

| Station | Probability | Same week last year | Last 28 days |
|---|---|---|---|
| University Ave & 57th St | 99.9% | 900 | 3,472 |
| Ellis Ave & 60th St | 99.8% | 799 | 3,489 |
| Kingsbury St & Kinzie St | 99.8% | 718 | 4,065 |
| Clark St & Elm St | 99.8% | 651 | 3,698 |
| Clinton St & Madison St | 99.8% | 635 | 3,686 |
| Wells St & Huron St | 99.8% | 531 | 2,665 |
| Wilton Ave & Belmont Ave | 99.8% | 551 | 2,434 |
| Clinton St & Washington Blvd | 99.7% | 746 | 3,360 |
| Wells St & Concord Ln | 99.7% | 619 | 3,523 |
| Streeter Dr & Grand Ave | 99.7% | 791 | 6,149 |

Stations that only just make the 50% cut are toss-ups. Examples: Halsted St & 18th St (51%), Western Ave & Division St (52%), Artesian Ave & Hubbard St (52%). Each had roughly 460–590 starts in the last 28 days.

Full lists:
- `frame/likely_stations.csv`: the 313 stations over 50%
- `frame/predictions.csv`: all 1,614 stations with their probabilities

## Why this is a prediction
The data ends on Sunday 2024-10-20. "Next week" means Mon 2024-10-21 to Sun 2024-10-27, which is after the last ride in the file, so those counts have to be forecast.

## How sure
I checked the method by forecasting a week we already have the answer for: the 7 days starting 2024-09-23.
- **Calls:** it got 98.4% of stations right on the yes/no question.
- **Count:** it predicted about 365 stations would reach 100, and 353 actually did.
- **Ranking:** it almost always scored a real 100+ station above one that fell short (AUC 0.999).

Two things could make next week differ from the forecast:
- **Season:** ridership in late October falls from week to week, which is why the expected count here (305) is below the September test week (353).
- **Weather:** a cold or rainy week could push the toss-up stations below 100.

## Method
Each row of the table is one station on one start date, using every 28 days back to February 2023. For each row the model sees the station's ride starts in the previous 7, 28, 91 and 365 days, the same week a year earlier, days active, and the season. It learns whether the following 7 days reached 100 starts. TabPFN (classification) was run twice: once for the forecast and once for the backtest.

```json
{
  "data": "divvy_to_2024-10-20.csv",
  "time_col": "started_at",
  "entity": "start_station_name",
  "measure": {"agg": "count"},
  "horizon_days": 7,
  "predict_from": "2024-10-21",
  "target": {"type": "above", "threshold": 99.5},
  "active_within_days": 91,
  "backtest": true
}
```
Commands I ran: `python tools/frame.py spec.json --out frame`, then TabPFN fit and predict, then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 30`.

Notes:
- The threshold of 99.5 makes the cutoff "100 or more" whole rides.
- Rides with no start station (about 17%, mostly e-bikes and scooters parked away from a dock) are left out.
