# Member rides, 21 Oct – 3 Nov 2024

**About 157,000 member rides** (likely range 140,000–172,000).

## Why this is a prediction
The data ends on 2024-10-20. The next two weeks (2024-10-21 to 2024-11-03) are not in the file yet.

## How sure it is
TabPFN wasn't available in this session, so no model was fitted and there's no backtest. This is a judgement estimate based on two patterns in the daily member counts:

| Window | Member rides |
|---|---|
| Last 14 days (7–20 Oct 2024) | 175,209 |
| Same 14 days last year (7–20 Oct 2023) | 158,340 |
| **Target window last year (21 Oct – 3 Nov 2023)** | **144,286** |

- **Seasonal decline:** in 2023, rides dropped about 9% from the 7–20 Oct window to the 21 Oct – 3 Nov window. Applying that drop to this year's 175,209 gives about 160,000.
- **Growth over last year:** in recent windows, member rides ran 3–11% above the year before. Applying about 7% growth to last year's 144,286 gives about 154,000.

Averaging the two gives about 157,000. Weather in late October moves daily rides a lot. For example, 15 Oct 2024 had only 6.5k rides. That is why the range is about ±10%.

## Code
```python
import pandas as pd
d = pd.read_csv('divvy_to_2024-10-20.csv', usecols=['started_at','member_casual'])
d = d[d.member_casual == 'member']
s = pd.to_datetime(d.started_at.str[:10]).value_counts().sort_index()
for a, b in [('2023-10-21','2023-11-03'), ('2023-10-07','2023-10-20'), ('2024-10-07','2024-10-20')]:
    print(a, b, s[a:b].sum())
```
