# Top 5 stations by ride starts, 2023

| # | Station | Station ID | Ride starts |
|---|---|---|---|
| 1 | Streeter Dr & Grand Ave | 13022 | 63,249 |
| 2 | DuSable Lake Shore Dr & Monroe St | 13300 | 40,288 |
| 3 | Michigan Ave & Oak St | 13042 | 37,383 |
| 4 | DuSable Lake Shore Dr & North Blvd | LF-005 | 35,966 |
| 5 | Clark St & Elm St | TA1307000039 | 35,805 |

Next were Kingsbury St & Kinzie St (34,966) and Wells St & Concord Ln (33,590).

Note: 875,716 of 2023's 5,719,877 rides (15%) have no start station. They are left out of the count.

**Why a lookup:** the question asks about 2023, and the data runs to 2024-10-20. The whole year is in the file, so this is a direct count. Nothing needs to be predicted.

**Code:**
```python
import pandas as pd
df = pd.read_csv("divvy_to_2024-10-20.csv", usecols=["started_at", "start_station_name", "start_station_id"])
d = df[df.started_at.str.startswith("2023")]
print(d.start_station_name.value_counts().head(5))
```
