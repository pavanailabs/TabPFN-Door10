# Stations likely to beat last year, 21 Oct to 3 Nov 2024

## Answer
Out of 1,755 active stations, **469 are more likely than not to get more ride starts** from 21 Oct to 3 Nov 2024 than in the same two weeks last year (23 Oct to 5 Nov 2023, shifted so the weekdays line up). The probabilities add up to about **748 stations** in total. The 469 are only the stations where a gain is more likely than not. Many others are close to a coin flip.

The stations most likely to beat last year:

| Station | P(beat last year) | Same window last year | Last 28 days |
|---|---:|---:|---:|
| Buckingham Fountain | 0.99 | 338 | 1,455 |
| California Ave & Granville Ave | 0.99 | 19 | 120 |
| Ping Tom Park (East) | 0.98 | 30 | 170 |
| Wilton Ave & Diversey Pkwy* | 0.98 | 16 | 610 |
| W Washington Blvd & N Peoria St | 0.98 | 87 | 200 |
| Canal St & Madison St | 0.96 | 834 | 3,196 |
| Damen Ave/Coulter St | 0.96 | 35 | 105 |
| Lake Park Ave & 47th St | 0.95 | 37 | 314 |
| Pulaski Rd & 51st St | 0.94 | 23 | 111 |
| Damen Ave & Cullerton St | 0.92 | 65 | 326 |
| N Carpenter St & W Lake St | 0.92 | 104 | 322 |
| Monticello Ave & Irving Park Rd | 0.91 | 76 | 282 |
| Millennium Park | 0.90 | 716 | 3,771 |

The full ranked list of all 1,755 stations is in `frame/predictions.csv`. The 469 stations with a probability of at least 0.5 are in `answer.json` under `value`.

## Why this is a prediction
The data ends on 2024-10-20. The question asks about the next two weeks (2024-10-21 to 2024-11-03), which are not in the file yet.

## How sure
- **Method:** TabPFN was not available in this session, so I did not use a trained model. I used a simple rule I set by hand:
  - Start from each station's starts in the same window last year.
  - Multiply by how the station's last 28 days compare with the same 28 days a year earlier. Quiet stations are pulled toward the system-wide ratio, which is currently 1.09, meaning the system as a whole is up about 9% on last year.
  - Turn the result into a probability, allowing for normal random variation plus 25% extra.
- **Backtest on the three latest two-week windows in the data (Sep to Oct 2024):**
  - The rule picked the right side, beat or didn't beat last year, for **58–61%** of stations.
  - It ranked stations better than chance but only modestly (AUC 0.58–0.65).
  - In two of the three windows it predicted fewer stations would beat last year than actually did. So the 469 count is probably on the low side.
- **Treat it as a lean, not a guarantee.** Two weeks of station-level rides depend heavily on weather, events and station moves, and none of that is in the data.
- **Stations marked with `*`** may have moved or been renamed. A big jump at one of them can come from the station change rather than more riders.

## Code
- `agg.py` turns the trip file into daily ride starts per station.
- `rule.py` applies the rule above, runs the backtest and writes `frame/predictions.csv`.
- `write_answer.py` writes `answer.json`.

The core of the rule:
```python
ly    = starts[t-364 : t-364+14]                    # same window last year
ratio = (last28 + 60*sys_ratio) / (last28_ly + 60)  # shrunk year-over-year trend
exp   = ly * ratio
sd    = sqrt(exp + (0.25*exp)**2 + 1)
p     = 1 - Phi((ly + 0.5 - exp) / sd)
```
