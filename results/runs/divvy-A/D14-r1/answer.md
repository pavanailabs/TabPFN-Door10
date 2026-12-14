# Stations likely to have at least 100 ride starts next week (Oct 21–27, 2024)

**310 stations** have a 50% or higher chance of reaching 100 or more ride starts next week. For **252** of them the chance is 90% or more. Adding up every station's probability gives about **302** stations expected to reach 100.

The most certain ones (probability about 99.8–99.9%):

| Station | Same week last year | Last 28 days |
|---|---|---|
| Kingsbury St & Kinzie St | 718 | 4,065 |
| Clark St & Elm St | 651 | 3,698 |
| Clinton St & Madison St | 635 | 3,686 |
| Wells St & Concord Ln | 619 | 3,523 |
| Clinton St & Washington Blvd | 746 | 3,360 |
| Canal St & Madison St | 488 | 3,196 |
| Wells St & Elm St | 585 | 3,063 |
| Clinton St & Jackson Blvd | 514 | 3,007 |
| Wells St & Huron St | 531 | 2,665 |
| Wilton Ave & Belmont Ave | 551 | 2,434 |

About 59 stations are toss-ups (20–80%). They are mostly stations with roughly 450–600 starts in the last 28 days, such as Logan Blvd & Elston Ave, Leavitt St & North Ave and Blue Island Ave & 18th St. The full ranked list is in `answer.json` (`value`). Every station's probability is in `frame/predictions.csv`.

## Why this is a prediction
The data ends on Sunday 2024-10-20. "Next week" is 2024-10-21 to 2024-10-27, so those counts are not in the file yet.

## How sure
I tested the method on the last week I could check, Sep 23–29, 2024. Its yes/no call was right for 98.6% of stations. It expected about 364 stations to reach the threshold and 353 actually did. It also almost always gave higher probabilities to the stations that reached it than to the ones that didn't (AUC 0.999).

One caveat: that test week was a warmer late-September week. Late October gets cooler, and weather can swing the borderline stations either way.

## Spec
`spec.json`: one row per `start_station_name`, measure = count of rides, `horizon_days` 7, `predict_from` 2024-10-21, target = `above` 99.5 (that is, 100 or more), stations active in the last 90 days, backtest on. Rides with no start station (about 17%) are not counted.
