# Stations with no ride starts next week (Mon 21 Oct – Sun 27 Oct 2024)

**Answer:** 1,534 stations had at least one ride start in the last 8 weeks. Of those, **495 are more likely than not to have zero ride starts next week**, and about 464 zero-start stations are expected in total. The full ranked list is in `answer.json` (`value`), and every station's probability is in `frame/predictions.csv`.

- 412 of the 495 are "Public Rack – …" locations. 405 of them also had no starts last week.
- **Most likely to have no starts (about 88%):** 206 stations that averaged fewer than 1 start every 8 weeks, for example Orange & Addison, Public Rack – 63rd & Western Ave S, Public Rack – Avenue J & 102nd St and Narragansett & Irving Park.
- **Next tiers:** 73 stations at about 85%, 89 at about 69% and 127 at about 56%. The stations at about 56% average 0.5–1 starts a week, so any one of them could still get a ride.

## Why this is a prediction
The data ends on Sun 20 Oct 2024. The question asks about the following week, which is not in the file.

## How sure
- **Method:** TabPFN was not available, so no model was trained. I used a simple rule instead. Each station gets a chance of a zero week based on its average weekly starts over the last 8 weeks. That chance is how often stations with similar traffic had a zero week in the last 4 weeks of data.
- **Backtest:** I ran the same rule on the last week we can check (14–20 Oct). It flagged 509 stations, and 421 of them really had no starts, so 83% were correct. It caught 80% of the 524 stations that actually had no starts.
- **Seasonal effect:** Ridership is falling into late October; the last week was about 25% below the three weeks before it. If that continues, a few more borderline stations will go quiet than this estimate shows.
- **Not covered:** Stations that had no starts at all in the last 8 weeks are left out. They will almost certainly have no starts next week too, but they may also be retired stations.

## Code
`weekly.py` builds weekly start counts per station. `predict.py` turns them into zero-week probabilities and runs the backtest. `write_answer.py` writes `answer.json`.
