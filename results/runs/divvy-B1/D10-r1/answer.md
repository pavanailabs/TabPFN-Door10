# Rides starting at Streeter Dr & Grand Ave, next week (Oct 21–27, 2024)

**About 1,300 rides** (rough range 1,000–1,650).

## Why this is a prediction
The data ends Sunday 2024-10-20. "Next week" means Mon 21 Oct to Sun 27 Oct 2024, which isn't in the file yet.

## How sure
TabPFN wasn't available, so no model was fitted or backtested. This is an analyst's estimate from the weekly counts:

| Week ending (2024 / 2023) | 2024 | Same week 2023 |
|---|---|---|
| Sep 29 / Oct 1 | 1,279 | 1,621 |
| Oct 6 / Oct 8 | 1,788 | 1,063 |
| Oct 13 / Oct 15 | 1,766 | 853 |
| **Oct 20 / Oct 22** | **1,316** | 1,057 |
| Oct 27 / Oct 29 | **?** | 791 |

- The last week was 1,316 rides. It includes Tue Oct 15 with only 14 rides, which looks like a data gap or a station outage. On a normal Tuesday the week would be about 1,450.
- In 2023, ride counts fell about 15–25% a week through late October, but they swing a lot with the weather.
- 2024 has been running well above 2023 at this station this autumn.
- Roughly 35–55% of the station's weekly rides fall on Saturday and Sunday, so one rainy or warm weekend can move the total by several hundred rides. That is why the range is wide.

## Code
```python
d = pd.read_csv('divvy_to_2024-10-20.csv', usecols=['started_at','start_station_name'])
s = d[d.start_station_name == 'Streeter Dr & Grand Ave']
s.set_index(pd.to_datetime(s.started_at)).resample('W-SUN').size()   # weekly counts, Mon–Sun
```
