# Will next week have more rides than last week?

**Probably yes, about a 65% chance.** Estimate for Oct 21–27: **~130,000 rides** (rough 80% range 105k–150k). Last week (Oct 14–20) had **120,768**.

## Why this is a prediction
The data ends Sun 2024-10-20, and "next week" (Oct 21–27) isn't in the file yet.

## How sure, and why
TabPFN wasn't available, so this is an analyst's judgement from the counts. No model was fitted.

- Last week was unusually weak: it fell 25% from the week before (161,278 → 120,768). Most of that was **Tue Oct 15 with only 8,375 rides**, about half a normal weekday. Swap in a typical day and the week would be about 129k.
- The late-week pace (Oct 16–20) was 17–22k/day, which works out to **~135k for a full week**.
- Seasonal decline is real (early Oct ran ~161k/week, and November will be lower). Last year shows the same pattern, though: a sharp mid-October dip week (105,675) was followed by a **higher** week (120,830, +14%).
- Main risk: weather. A cold or rainy week could put it below 121k, and the data says nothing about the weather.

| Week | Rides |
|---|---|
| Sep 30 – Oct 6, 2024 | 161,695 |
| Oct 7 – 13, 2024 | 161,278 |
| Oct 14 – 20, 2024 (last week) | 120,768 |
| Same period 2023: Oct 9–15 → Oct 16–22 | 105,675 → 120,830 |

## Code
```python
import pandas as pd
d = pd.read_csv('divvy_to_2024-10-20.csv', usecols=['started_at'])
c = pd.to_datetime(d.started_at.str[:10]).value_counts().sort_index()
w = c.resample('W-SUN').sum()   # weeks Mon–Sun
print(w['2024-08-15':]); print(w['2023-09-01':'2023-11-30']); print(c['2024-10-07':])
```
