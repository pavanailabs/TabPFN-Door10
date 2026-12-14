# Top 10 stations by ride starts, 21 Oct – 3 Nov 2024 (forecast)

| # | Station | Forecast | Last 14 days | Same window 2023 |
|---|---|---|---|---|
| 1 | Streeter Dr & Grand Ave | ~2,710 | 3,082 | 1,711 |
| 2 | DuSable Lake Shore Dr & Monroe St | ~1,980 | 2,473 | 957 |
| 3 | University Ave & 57th St | ~1,670 | 1,920 | 1,712 |
| 4 | Kingsbury St & Kinzie St | ~1,650 | 1,860 | 1,374 |
| 5 | Clinton St & Madison St | ~1,560 | 1,675 | 1,199 |
| 6 | Ellis Ave & 60th St | ~1,520 | 1,763 | 1,569 |
| 7 | Clark St & Elm St | ~1,440 | 1,724 | 1,213 |
| 8 | Wells St & Concord Ln | ~1,440 | 1,615 | 1,152 |
| 9 | Millennium Park | ~1,420 | 1,811 | 731 |
| 10 | Canal St & Madison St | ~1,390 | 1,475 | 842 |

Just outside the top 10: Clinton St & Washington Blvd (~1,380) and Michigan Ave & Oak St (~1,330).

## Why this is a prediction
The data ends on 2024-10-20. "Will" and "next two weeks" point to 21 Oct – 3 Nov 2024, and none of that period is in the file.

## How sure
- The top 4 are clear. Streeter Dr & Grand Ave leads by a wide margin. Places 5–12 are within about 10% of each other, so the order there could change.
- TabPFN wasn't available in this session, so no model was fitted and there are no 80% ranges or model backtest scores. I made the forecast myself with a simple rule: each station's last 14 days × its own drop between the same two weeks last year (shrunk halfway toward the system-wide drop of 0.87).
- Rough check: in 2023, ranking stations by their 7–20 Oct rides got 8 of the true top 10 for 21 Oct – 3 Nov.
- Lakefront and tourist stations (Monroe St, Millennium Park) dropped the most last year (about 0.70×), so their places are less certain.

## Code
- `feat.py`: counts ride starts per station for the last 14 and 28 days, the 2023 window and the 2023 prior 14 days, plus the 2023 backtest overlap.
- `predict.py`: forecast = last_14 × (0.5 × station 2023 ratio + 0.5 × 0.868), sorted, and written to `frame/predictions.csv`.
