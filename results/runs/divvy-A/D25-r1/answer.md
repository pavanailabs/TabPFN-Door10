# Which riders will cancel their membership next month?

## Answer
This data can't answer it. No riders can be named, and no prediction was made.

## Why it is out of scope
- Each of the 10.9M rows is one **anonymous trip**: start/end time, stations, bike type and a `member_casual` flag.
- **There's no rider ID.** You can't tell which trips belong to the same person, so there's no "rider" to rank.
- **There's no membership start, renewal or cancellation event.** The outcome we'd need to learn from ("cancelled") never appears.
- A forecast that names riders would be made up, so none is given.

## What the data can answer instead
- How many **member trips** to expect from 2024-10-21 to 2024-11-20, in total or per station. A drop would be a fleet-level sign of churn or seasonality, not a list of riders.
- Which **stations** are likely to see a falling share of member trips next month.
- For rider-level churn, you'd need a membership table with a member ID, signup date, cancellation date and rides per member.

## Method
I ran `python tools/profile.py divvy_to_2024-10-20.csv`. It showed 7 columns and no ID or membership-status-over-time column. I didn't build a spec or call TabPFN.
