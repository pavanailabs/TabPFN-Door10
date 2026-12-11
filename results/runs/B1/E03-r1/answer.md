# How many orders will November 2011 end with?

**About 2,805 orders** (likely range about 2,745–2,865).

- Already recorded for 1–24 Nov: **2,255** orders
- Expected for 25–30 Nov: **about 550** (range about 490–610)

## Why this is a prediction
The data stops on Thu 24 Nov 2011, but November runs to the 30th. The last six days (five trading days, since the shop does not trade on Saturdays) are not in the file yet.

## How sure
TabPFN was not available in this session, so I did not train a model. The estimate is my own judgement from the data:
- **Recent pace by weekday** (average of the last two of each weekday): Fri ~105, Sun ~95, Mon ~103, Tue ~120, Wed ~130, which adds up to **~553**.
- **Last year:** 25–30 Nov 2010 had **552** orders, and Nov 2011 is running about 4% ahead of Nov 2010 to the same date (2,255 vs 2,167). Full Nov 2010 had 2,719.
- **Check against last year:** the same weekday-pace rule applied on 24 Nov 2010 would have predicted 533 for the rest of that month. The actual figure was 552, so the rule was about 3.5% low. That makes a range of about ±60 on the remaining days reasonable.

## Code
```python
d = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
d['day'] = d.InvoiceDate.dt.normalize()
daily = d.groupby('day').Invoice.nunique()          # orders per day
nov = d[(d.day >= '2011-11-01') & (d.day <= '2011-11-30')]
nov.Invoice.nunique()                               # 2255 through 24 Nov
# forecast 25-30 Nov = sum over Fri/Sun/Mon/Tue/Wed of the mean of the last two same-weekday counts
```
