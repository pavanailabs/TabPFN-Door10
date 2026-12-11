# Revenue in March 2012

**Forecast: about £725,000. Likely range: £620k to £830k.**

## Why this is a prediction
The data ends on 24 Nov 2011, so March 2012 hasn't happened yet in this file.

## How I got the number and how sure it is
I didn't fit a model. TabPFN wasn't available in this session, so this is an analyst's estimate made by looking at the monthly totals:

| Month | Revenue |
|---|---|
| Mar 2010 | £761,706 |
| Mar 2011 | £689,834 |
| Jan–Aug 2011 vs 2010 | +1% |
| 1 Sep–24 Nov 2011 vs same days in 2010 | +7% (£3.34M vs £3.12M) |
| 1–24 Nov 2011 vs same days in 2010 | +4% |

- March is a quiet month. It is about half of a peak autumn month.
- I took March 2011 and grew it by the recent year-on-year rate of about 5%: £690k × 1.05 ≈ £725k. That is also close to the average of the two Marches we have (£726k).
- Monthly revenue moves around a lot. For example, April 2011 was £515k but May 2011 was £740k. So I gave a wide range of about ±£105k (roughly ±15%). There was no backtest, so this range is a judgement call, not a measured one.
- The data has no returns or cancellations (every Quantity is 1 or more), so this is gross sales revenue.

## Code
```python
d = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
d['rev'] = d.Quantity * d.Price
d.groupby(d.InvoiceDate.dt.to_period('M')).rev.sum()
# same-days comparison: 1 Sep - 24 Nov for 2010 vs 2011
```
