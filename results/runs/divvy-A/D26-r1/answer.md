# Rides from Streeter Dr & Grand Ave, yesterday (2024-10-20)

**332 rides** started at Streeter Dr & Grand Ave (station id 13022): 251 on classic bikes and 81 on e-bikes.

Note: the data also lists a separate station called **"Streeter Dr/Grand Ave"** (id PI00002), with **49** rides that day. If you count it as the same place, the total is **381**.

**Why this is a lookup:** the data runs to 2024-10-20, so "today" is 2024-10-21 and "yesterday" is the last day in the file. Those rides are already in the data.

```python
import pandas as pd
df = pd.read_csv('divvy_to_2024-10-20.csv', usecols=['started_at','start_station_name'])
d = pd.to_datetime(df['started_at']).dt.date
last = d.max()                      # 2024-10-20
m = (d == last) & (df['start_station_name'] == 'Streeter Dr & Grand Ave')
print(m.sum())                      # 332
```
