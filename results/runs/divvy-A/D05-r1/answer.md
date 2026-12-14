# Median ride length, July 2024

**About 11.07 minutes (11 min 4 s)**, across 749,004 rides that started in July 2024.

**Why this is a lookup:** the data runs from 2023-01-01 to 2024-10-20, so July 2024 is already in the file. The answer comes straight from the data.

**Code:**
```python
import pandas as pd
df = pd.read_csv('divvy_to_2024-10-20.csv', usecols=['started_at','ended_at'])
s = pd.to_datetime(df.started_at); e = pd.to_datetime(df.ended_at)
m = (s >= '2024-07-01') & (s < '2024-08-01')
d = (e[m] - s[m]).dt.total_seconds() / 60
print(len(d), d.median())   # 749004 11.0667
```
Rides are counted in July by their start time. No ride had a negative duration, so none were dropped.
