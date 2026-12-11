# Distinct customers ordering 25 Nov – 8 Dec 2011

**About 940 different customers. The likely range is roughly 860 to 1,020.**

## Why this is a prediction
The data stops on 24 Nov 2011. This window starts the next day, so the number isn't in the file yet. I counted only orders that have a CustomerID; 22% of rows have none.

## How sure it is
TabPFN wasn't available in this session. I didn't fit a model and made this estimate by hand from comparable windows. All of them have 12 trading days:

| Window | Distinct customers |
|---|---|
| 11–24 Nov 2010 | 923 |
| **25 Nov – 8 Dec 2010** (same window last year) | **851** |
| 14–27 Oct 2011 | 703 |
| 28 Oct – 10 Nov 2011 | 881 |
| 11–24 Nov 2011 (last two weeks) | 999 |

- **Recent pace:** about 999 customers in the last two weeks, and the trend was still rising.
- **Last year:** the same window was 8% lower than the two weeks before it (851 vs 923). Last year's peak came in mid-November and early December was weaker.
- **Year on year:** customer counts are running about 8% above last year. 851 × 1.08 ≈ 920.

I blended these into about 940. There was no backtest, so treat the range as a judgement call rather than a measured interval.

## Code
```python
d = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate']).dropna(subset=['CustomerID'])
n = lambda a, b: d.loc[(d.InvoiceDate >= a) & (d.InvoiceDate < b), 'CustomerID'].nunique()
n('2010-11-25', '2010-12-09'); n('2010-11-11', '2010-11-25'); n('2011-11-11', '2011-11-25')
```
