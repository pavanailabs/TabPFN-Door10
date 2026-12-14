# Electric bike rides in August 2024

**402,725 rides** were taken on electric bikes in August 2024.

For context, August 2024 also had 352,997 classic bike rides and 82 electric scooter rides. Scooters are not counted in the total above.

**Why this is a lookup:** the data runs from 2023-01-01 to 2024-10-20, so August 2024 is already in the file. The answer is a count of existing rows. Rides are assigned to a month by their `started_at` time.

```python
import pandas as pd
df = pd.read_csv('divvy_to_2024-10-20.csv', usecols=['started_at','rideable_type'])
aug = df[df.started_at.str.startswith('2024-08')]
print((aug.rideable_type == 'electric_bike').sum())   # 402725
```
