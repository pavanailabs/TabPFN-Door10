# Stations where casual riders will start more rides than members, week of 21–27 Oct 2024

## Answer
**168 stations** are more likely than not to have more casual starts than member starts next week. Most of them are small stations with only a few rides a week. **53 stations** have real traffic (10 or more rides a week). The surest busy stations are the lakefront and museum stations:

| Station | P(casual > member) | Rides / wk | Last week casual / member | Same week 2023 casual / member |
|---|---|---|---|---|
| Streeter Dr & Grand Ave | 1.00 | ~1,540 | 1099 / 217 | 558 / 233 |
| DuSable Lake Shore Dr & Monroe St | 1.00 | ~1,170 | 825 / 182 | 338 / 110 |
| Shedd Aquarium | 1.00 | ~650 | 528 / 52 | 240 / 76 |
| Field Museum | 1.00 | ~370 | 280 / 53 | 95 / 19 |
| Buckingham Fountain | 1.00 | ~360 | 320 / 43 | 168 / 28 |
| Dusable Harbor | 1.00 | ~640 | 443 / 145 | 216 / 94 |
| Adler Planetarium | 1.00 | ~450 | 228 / 68 | 171 / 79 |
| McCormick Place | 1.00 | ~400 | 118 / 61 | 96 / 42 |
| Millennium Park | 0.99 | ~940 | 486 / 241 | 223 / 168 |
| Michigan Ave & Ida B Wells Dr | 0.99 | ~250 | 102 / 54 | 21 / 74 |
| Michigan Ave & 8th St | 0.98 | ~700 | 290 / 183 | 176 / 162 |
| Michigan Ave & Oak St | 0.92 | ~820 | 376 / 244 | 198 / 234 |

**Toss-ups (about 50–60%):** DuSable Lake Shore Dr & North Blvd, Lakefront Trail & Wilson Ave, Evanston Civic Center, Michigan Ave & Jackson Blvd, Michigan Ave & Madison St. The full ranked list is in `frame/predictions.csv`.

## Why this is a prediction
The question says "will … next week". Next week (21–27 Oct 2024) comes after the last date in the data (20 Oct 2024), so the answer is not in the file yet.

## How sure
- **No model was used.** TabPFN was not available in this session, so these probabilities are my own estimates from the counts. For each station I took the casual share over the last 4 weeks, gave the latest week extra weight, and pulled small stations toward the citywide share. I then subtracted 3 points, because the casual share kept falling through late October in 2023.
- The busy lakefront and museum stations are safe calls. Casual riders outnumbered members there in every recent week and in the same week of 2023.
- Small stations are noisy. Week to week, only about half of the stations with a casual majority keep it (141 of 304 last week).
- **Backtest:** I ran the same rule using only one week of history. It was right about **46–55% of the time** on the stations it named, and it found **30–40%** of the stations that actually had a casual majority. The forecast above uses 4 weeks of history, so it should do somewhat better, but expect misses among the small stations.
- Weather can move the casual share a lot in late October, and none of these numbers account for it.

## Code
`scripts/agg.py` counts casual and member rides per start station for these windows: the last week, the week before, the last 4 weeks, the same week in 2023 and the week before that. `scripts/judge.py` turns those counts into probabilities:
```python
c = c4 + c1; m = m4 + m1                              # 4-week counts + last week again
s = (c + 0.36*8) / (c + m + 8) - 0.03                 # shrunk casual share, seasonal drop
n = (c4 + m4) / 4                                     # expected weekly rides
p = sigmoid((s - 0.5) * 4 * sqrt(min(n, 60) + 1)) * (1 - exp(-n))
```
