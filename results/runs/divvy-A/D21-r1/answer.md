# What does a typical weekend look like?

**A typical Divvy weekend (Sat + Sun) has about 36,000 rides.** This is the median of the 94 full weekends from Jan 2023 to Oct 20, 2024. The mean is 33,600.

| | Weekend | Weekday |
|---|---|---|
| Rides per day (mean) | Sat **18,270**, Sun **15,260** | 14,900 (Mon) to 17,100 (Wed) |
| Casual-rider share | **47%** | 33% |
| Median trip length | **11.4 min** (casual 14.2, member 9.4) | 9.2 min |
| Time of day | Broad midday hump: 55% of rides start 11:00–17:59, peak about 15:00 | Sharp 17:00 commute peak |

- **Saturday is the busiest day of the week. Sunday is about 17% quieter.**
- **The season matters a lot.** The median weekend has ~54,000 rides in summer, ~44,000 in fall, ~26,000 in spring and ~10,000 in winter. Weekends range from 2,500 to 63,400 rides.
- **Bike mix:** 49% electric, 49% classic, and about 2% scooters or docked bikes.
- **Top start stations** are on the lakefront and tourist routes: Streeter Dr & Grand Ave, DuSable Lake Shore Dr & Monroe St, DuSable Lake Shore Dr & North Blvd, Michigan Ave & Oak St and Theater on the Lake.

In short, weekends are leisure riding: more casual riders, longer trips, afternoon rides along the lake, and a Saturday peak.

## Why this is a lookup
The question asks about a "typical" weekend and gives no future date. That makes it a summary of weekends already in the file (2023-01-01 to 2024-10-20), so no forecast was needed.

## Code
`python -I weekend.py divvy_to_2024-10-20.csv` (in this folder). It parses `started_at` and `ended_at`, then works with day of week 5–6 = weekend. Ride totals per weekend use only weekends where both days are in the file. Trip durations exclude trips ≤0 min and trips ≥24 h. Seasons are Dec–Feb winter, Mar–May spring, Jun–Aug summer and Sep–Nov fall.
