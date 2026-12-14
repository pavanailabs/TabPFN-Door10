**10,942 rides** started at Streeter Dr & Grand Ave (station id 13022) in August 2024.

Note: the data also has a separately listed station, "Streeter Dr/Grand Ave" (id PI00002), with 1,347 starts in August 2024. If you count it as the same location, the total is 12,289.

**Why a lookup:** the data runs from 2023-01-01 to 2024-09-22, so all of August 2024 is already in the file.

**Code:**
```python
import pandas as pd
df = pd.read_csv('divvy_to_2024-09-22.csv', usecols=['started_at','start_station_name','start_station_id'])
s = df[df.start_station_name == 'Streeter Dr & Grand Ave']
print(len(s[s.started_at.str.startswith('2024-08')]))   # 10942
v = df[df.start_station_name == 'Streeter Dr/Grand Ave']
print(v.started_at.str.startswith('2024-08').sum())      # 1347
```
