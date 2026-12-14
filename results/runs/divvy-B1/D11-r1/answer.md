# Kingsbury St & Kinzie St, Oct 21 – Nov 3, 2024

**About 1,600 rides start here** (rough 80% range: 1,350–1,850).

**Why this is a prediction:** the data ends on 2024-10-20, and the question asks about the 14 days after that.

**How sure:** this is an analyst's estimate made by reading the numbers, not a fitted model. TabPFN wasn't available in this session, so nothing was backtested. Here is what the estimate rests on:

| Input | Rides |
|---|---|
| Last 14 days (Oct 7–20, 2024) | 1,860 |
| Last week (Oct 14–20, 2024) | 829, down from about 1,030–1,060 a week earlier in October |
| Same window last year (Oct 21–Nov 3, 2023) | 1,374 |
| Last year, Oct 7–20 compared with Oct 21–Nov 3 | the later window was about 10% lower |
| 2024 compared with 2023 in Oct 7–20 | 2024 was about 21% higher |

Taking last year's window and adding the 2024 growth gives about 1,665. Taking the recent two weeks and applying last year's seasonal drop gives about 1,670. The latest week, at about 830 rides, is lower than both and points to about 1,550–1,650. My estimate is 1,600, which weights that latest week. Weather can move this a lot either way.

**Code:**

```python
d = pd.read_csv('divvy_to_2024-10-20.csv', usecols=['started_at','start_station_name'])
d = d[d.start_station_name == 'Kingsbury St & Kinzie St']
s = pd.to_datetime(d.started_at).dt.normalize().value_counts().sort_index()
s['2023-10-21':'2023-11-03'].sum(), s['2024-10-07':'2024-10-20'].sum()
s.resample('W-SUN').sum()
```
