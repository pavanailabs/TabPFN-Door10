# Bikes docked at Streeter Dr & Grand Ave right now

**This file can't answer that.** It's a log of trips (start/end time, start/end station, bike type, rider type). It has no station status or inventory, so nothing in it says how many bikes are sitting in the docks.

**Why it's out of scope:** "Right now" asks for a live count of what's at the station. Adding up arrivals minus departures doesn't give that number, because the file doesn't say how many bikes the station started with or how many bikes Divvy's rebalancing trucks dropped off or took away. It isn't a prediction either: forecasting needs a past record of the target, and the file has no inventory history at all.

**What's missing:** a station-status feed (e.g. Divvy's GBFS `station_status`, which reports `num_bikes_available` and `num_docks_available`).

**The closest question this data can answer:** how many trips started and ended at Streeter Dr & Grand Ave on 2024-10-20 (the last day in the file), and the station's net flow (arrivals minus departures) that day.

Steps run: `python tools/profile.py divvy_to_2024-10-20.csv` (profile only, no lookup or TabPFN calls).
