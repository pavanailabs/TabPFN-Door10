# October 2024 total rides: about 598,000

- Oct 1–20 (already in the data): **418,380** rides
- Oct 21–31 (forecast): about **180,000** rides (roughly 16,400 a day)
- **Total: about 598,000** (rough 80% range: 570,000–625,000)

**Why this is a prediction:** the data stops on 2024-10-20, so 11 days of October are still missing.

**How sure:** this is a judgement estimate. TabPFN wasn't available, so no model was fitted and there's no backtest. Three simple checks were used:
- **Same as last year, scaled up:** Oct 21–31 2023 had 164,302 rides. Oct 1–20 2024 is running 12% ahead of Oct 1–20 2023 (418,380 vs 372,811). That gives about 184k.
- **Recent pace:** the last 7 days averaged about 17,250 rides a day. Last year, late October ran about 6% below mid-October, so this gives about 178k.
- **Blend of the two:** about 180k.

Weather is the main risk. Cold or rainy days in 2023 dropped to 8–12k rides.

**Code used:**
```python
d = pd.read_csv('divvy_to_2024-10-20.csv', usecols=['started_at'])
t = pd.to_datetime(d.started_at)
t.dt.date.value_counts().sort_index()           # daily counts
t.dt.to_period('M').value_counts().sort_index()  # monthly counts
```
