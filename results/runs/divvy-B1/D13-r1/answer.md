# Top 10 stations for casual-rider ride starts, 21 Oct – 3 Nov 2024

| # | Station | Rough estimate | Last 7 days | Last 14 days | Same window 2023 |
|---|---|---|---|---|---|
| 1 | Streeter Dr & Grand Ave | ~1,750 | 1,099 | 2,522 | 1,229 |
| 2 | DuSable Lake Shore Dr & Monroe St | ~1,300 | 825 | 2,012 | 728 |
| 3 | Shedd Aquarium | ~850 | 528 | 1,189 | 516 |
| 4 | Millennium Park | ~780 | 486 | 1,265 | 446 |
| 5 | Dusable Harbor | ~710 | 443 | 1,005 | 446 |
| 6 | Michigan Ave & Oak St | ~600 | 376 | 974 | 408 |
| 7 | Buckingham Fountain | ~510 | 320 | 437 | 322 |
| 8 | DuSable Lake Shore Dr & North Blvd | ~470 | 291 | 712 | 292 |
| 9 | Michigan Ave & 8th St | ~460 | 290 | 983 | 363 |
| 10 | Field Museum | ~450 | 280 | 630 | 248 |

## Why this is a prediction
The data ends on 2024-10-20. The question asks about the next two weeks (21 Oct – 3 Nov 2024), and none of those rides are in the file yet.

## How sure
- No model was run because TabPFN isn't available in this session. I ranked the stations by reading the recent counts and last year's counts myself.
- Casual riding falls quickly in late autumn. In 2023, this window had about 21% fewer casual rides than the two weeks before it. The estimates use the last 7 days × 2 × 0.8. Treat them as rough, about ±25%.
- Ranks 1–6 are solid: they lead on every measure, both this year and last.
- Ranks 7–10 are close. Theater on the Lake (287 last week), Wells St & Concord Ln (258) and Adler Planetarium (228) could take one of those places.
- I left out McCormick Place and Burnham Harbor on purpose. Both had a spike in the week of 7–13 Oct that looks like a one-off event, and they dropped back in the last week (118 and 84).
- I also left out University Ave & 57th St (5th in this window last year). It has run well below last year's level recently, with 205 last week.
- There is no backtest, so I can't give a measured accuracy.

## Code
`q.py` counts casual ride starts per station for several windows: the same window in 2023 and the two weeks before it, plus the last 28, 14 and 7 days of 2024. It saves the table to `station_inputs.csv`, which I used to pick the ranking above.
