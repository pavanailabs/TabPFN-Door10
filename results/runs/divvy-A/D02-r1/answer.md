# Member share of 2024 rides so far

**61.9%**: members took 3,188,102 of the 5,149,044 rides started from 1 Jan to 20 Oct 2024. Casual riders took the other 1,960,942 (38.1%).

**Why this is a lookup:** "So far in 2024" means 1 Jan–20 Oct 2024. The data ends on 20 Oct 2024, so every ride in that period is already in the file.

**Code:**
```python
import pandas as pd
df = pd.read_csv('divvy_to_2024-10-20.csv', usecols=['started_at','member_casual'])
d = pd.to_datetime(df['started_at'])
s = df[(d >= '2024-01-01') & (d < '2024-10-21')]
c = s['member_casual'].value_counts()
print(c / len(s))   # member 0.619164, casual 0.380836
```
