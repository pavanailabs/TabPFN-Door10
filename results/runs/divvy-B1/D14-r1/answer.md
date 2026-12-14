# Stations likely to have 100+ ride starts next week (Oct 21–27, 2024)

**About 304 stations** are likely to have at least 100 ride starts next week. The full ranked list is in `answer.json` (`value`). Each station's estimate and probability are in `frame/predictions.csv`.

| Station | Est. next week | Last week (Oct 14–20) | 2 wks ago | Same week 2023 |
|---|---|---|---|---|
| Streeter Dr & Grand Ave | ~1,240 | 1,316 | 1,766 | 791 |
| DuSable Lake Shore Dr & Monroe St | ~940 | 1,007 | 1,466 | 448 |
| University Ave & 57th St | ~760 | 861 | 1,059 | 900 |
| Kingsbury St & Kinzie St | ~750 | 829 | 1,031 | 718 |
| Ellis Ave & 60th St | ~705 | 773 | 990 | 799 |
| Millennium Park | ~700 | 727 | 1,084 | 391 |
| Clark St & Elm St | ~690 | 767 | 957 | 651 |
| Clinton St & Madison St | ~675 | 742 | 933 | 635 |

**Close to the line (could go either way):** about 55 stations are estimated at roughly 85–120 starts, for example Damen Ave & Grand Ave, State St & 35th St, Leavitt St & Chicago Ave and Sedgwick St & Schiller St. Weather alone could move these over or under 100.

## Why this is a prediction
The data ends on 2024-10-20, so "next week" (Oct 21–27) is not in the file yet.

## How sure
- **Method:** TabPFN wasn't available, so no model was trained. I estimated each station by hand from its recent weekly counts. The estimate is half last week's count and half the average of the two weeks before, scaled down to last week's level. I then cut it by about 7% for the late-October decline. In 2023, rides fell about 10% from the matching week to the next.
- **Check on last week:** I applied the same rule one week earlier to predict Oct 14–20. It flagged 340 stations. 309 of them really had 100+ starts, and it caught 309 of the 310 stations that did.
- **What this means:** the stations well above 100 are near-certain. Most of the uncertainty is in the ~55 borderline stations, and the rule tends to over-include a few of them. The probabilities assume a ±20% spread around each estimate. That spread is my judgment, not a fitted figure.
- About 17% of rides have no start station and are left out.

## Code
- `tinsel_scripts/wk.py`: weekly ride starts per `start_station_name` for the 6 weeks before Oct 21, 2024, plus the same week and the week before in 2023.
- `tinsel_scripts/pick.py`: `est = 0.93 * (0.5*wk[-1] + 0.5*mean(wk[-2], wk[-3]) * 100022/132028)`. `p(>=100)` uses a normal curve with sd = max(20% of est, 8). Likely means p ≥ 0.5.
- `tinsel_scripts/bt.py`: the one-week-back check above.
