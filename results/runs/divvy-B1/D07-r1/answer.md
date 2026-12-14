# Rides starting 21–27 Oct 2024

**About 125,000 rides** (likely range 105,000–145,000).

**Why a prediction:** the data ends on 20 Oct 2024, so the week asked about isn't in it yet.

**How sure:** moderately. TabPFN wasn't available in this session, so I didn't fit a model and there's no backtest. This is a judgement call based on:
- **Last week (14–20 Oct):** 120,768 rides. That total was pulled down by a very slow 15 Oct (8,375 rides). From 16 to 20 Oct riding recovered to about 17,000–22,500 a day, which works out to roughly 130,000 a week.
- **The seasonal drop:** weekly rides are falling as autumn goes on (about 161,000 a week in early October). Last year the matching week (23–29 Oct 2023) had 110,044 rides, 9% below the week before.
- **Growth on last year:** 2024 has been running about 5–30% above 2023.

The range is wide because of the weather. A cold or rainy week could bring it close to 100,000, and a mild one could push it toward 145,000.

**Code:**
```python
d = pd.read_csv('divvy_to_2024-10-20.csv', usecols=['started_at'])
c = pd.to_datetime(d.started_at).dt.normalize().value_counts().sort_index()
c.resample('W-SUN').sum()   # weekly totals, compared with the same weeks of 2023
```
