# Rides 21 Oct – 3 Nov 2024

**About 248,000 rides** (likely range roughly 215,000–280,000), ~17,700 per day.

## Why a prediction
The data ends on 2024-10-20; the whole 14-day window is after that, so it has to be forecast.

## How sure (judgement estimate, no model fitted)
- Same window last year (21 Oct – 3 Nov 2023): **205,077** rides.
- 2024 is running ahead of 2023: 7–20 Oct was 282,046 rides in 2024 vs 236,157 in 2023 (+19%).
- In 2023 the window was 0.87× the preceding two weeks; applied to 2024 that gives ~245k. Scaling last year by +19% gives ~244k. Recent non-rainy days (~19k/day) point a little higher, so ~248k.
- Main uncertainty is weather: a cold or rainy day can drop to 8–10k rides (15 Oct 2024, 29 Oct 2023), which is what the range covers.

## Code
```python
d = pd.read_csv('divvy_to_2024-10-20.csv', usecols=['started_at'])
s = pd.to_datetime(d.started_at.str[:10]).value_counts().sort_index()
s['2023-10-21':'2023-11-03'].sum()   # 205,077
s['2023-10-07':'2023-10-20'].sum()   # 236,157
s['2024-10-07':'2024-10-20'].sum()   # 282,046
```
