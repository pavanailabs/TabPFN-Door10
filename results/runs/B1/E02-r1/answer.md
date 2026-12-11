# Units sold on Friday 25 November 2011

**About 27,000 units.** Likely range: roughly 20,000 to 36,000.

**Why it's a prediction:** the data ends on 24 Nov 2011, so 25 Nov isn't in it yet.

**How sure:** not very. Daily totals swing a lot. TabPFN wasn't available in this session, so no model was fitted and there's no backtest. This is a judgement call based on the data:
- Last 4 Fridays: 23,975 / 35,119 / 28,924 / 23,880 units (average ≈ 28,000)
- Fridays in 2011 run about 10% below the average trading day. Weekdays over the last 4 weeks averaged about 31,000 units, which gives about 28,000 for a Friday.
- The same Friday last year (26 Nov 2010) sold only 17,365 units. Year-on-year volume is up, so I've pulled the estimate down only slightly, to 27,000.

**Code used:**
```python
d = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
s = d.groupby(d.InvoiceDate.dt.normalize()).Quantity.sum()
s['2011-10-20':]                          # recent daily units
s[s.index.dayofweek == 4]['2011-09-01':]  # recent Fridays
s['2010-11-15':'2010-12-05']              # same period last year
```
