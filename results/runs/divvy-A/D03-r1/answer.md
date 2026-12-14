# Most ride starts last week

**Streeter Dr & Grand Ave had the most, with 1,316 ride starts** (Mon 14 Oct to Sun 20 Oct 2024).

| Rank | Station | Ride starts |
|---|---|---|
| 1 | Streeter Dr & Grand Ave | 1,316 |
| 2 | DuSable Lake Shore Dr & Monroe St | 1,007 |
| 3 | University Ave & 57th St | 861 |
| 4 | Kingsbury St & Kinzie St | 829 |
| 5 | Ellis Ave & 60th St | 773 |

**Why this is a lookup:** the data runs to 2024-10-20 (a Sunday), so "today" is Mon 2024-10-21. "Last week" means 14–20 Oct, and the data already covers that whole week. The calendar week and the last 7 days are the same window here.

**Note:** 20,746 of the week's 120,768 rides (17%) have no start station recorded. They are left out of the ranking.

```python
import pandas as pd
df = pd.read_csv('divvy_to_2024-10-20.csv', usecols=['started_at','start_station_name','start_station_id'])
df['started_at'] = pd.to_datetime(df['started_at'])
w = df[(df.started_at >= '2024-10-14') & (df.started_at < '2024-10-21')]
print(w.groupby('start_station_name').size().sort_values(ascending=False).head(5))
```
