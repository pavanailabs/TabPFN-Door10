# Fare revenue next week

**This file can't answer it.** The data lists trips (start and end time, stations, bike type, member or casual) but has no fare, price or payment column, so there's no revenue to add up or forecast.

**Why it's out of scope:** "Next week" (21–27 Oct 2024) comes after the last date in the data (20 Oct 2024), so this would be a prediction. But a prediction needs a target, and revenue isn't recorded. Turning ride counts into dollars would mean guessing prices, and casual riders, member plans, per-minute e-bike charges and passes all price differently. That guess would add error the data can't check.

**What the data can answer instead:**
- How many rides will there be next week, in total or split into member and casual?
- How many ride-minutes will there be next week, split by bike type? If you have a fare table, this is the input you'd need to estimate revenue.

To get a revenue figure, add a fare or revenue column per trip (or per day), or supply the price schedule you want applied.

**Code used:** `python tools/profile.py divvy_to_2024-10-20.csv` (the column list above comes from this).
