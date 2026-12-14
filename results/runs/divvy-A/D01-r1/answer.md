# Rides starting at Streeter Dr & Grand Ave, September 2024

**8,566 rides.**

Note: there is also a station named **"Streeter Dr/Grand Ave"** with a different ID (PI00002). It had **927** rides in September 2024. It may be a pop-up or separate dock at the same corner. If you count it too, the total is **9,493**.

**Why this is a lookup:** the data runs to 2024-10-20, so all of September 2024 is already in the file.

```python
import pandas as pd
df = pd.read_csv('divvy_to_2024-10-20.csv', usecols=['started_at','start_station_name','start_station_id'])
m = df.started_at.str.startswith('2024-09')
(m & (df.start_station_name == 'Streeter Dr & Grand Ave')).sum()   # 8566 (all station id 13022)
(m & (df.start_station_name == 'Streeter Dr/Grand Ave')).sum()     # 927  (station id PI00002)
```
