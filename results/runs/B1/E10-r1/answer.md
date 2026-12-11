# White hanging heart T-light holders, 25 Nov - 8 Dec 2011

**About 2,800 units** (likely range 2,000-3,800) of WHITE HANGING HEART T-LIGHT HOLDER (85123A).

If you meant all four hanging heart T-light holders, add roughly 1,000-1,400 more. The other three are the red (21733), jar (84978) and zinc (84970S) ones. Together they sold 1,421 in the same window last year.

## Why it's a prediction
The data ends 24 Nov 2011. Your window (25 Nov to 8 Dec, 14 days) isn't in the file yet.

## How sure
TabPFN wasn't available in this session, so no model was fitted and nothing was backtested. I estimated the number from the history:

| Input | Units |
|---|---|
| Same 14 days last year (25 Nov-8 Dec 2010) | 3,482 |
| Last 28 days this year vs same 28 days last year | 4,630 vs 5,630 (-18%) |
| Last 14 days this year vs last year | 2,197 vs 2,384 (-8%) |
| "Recent pace" rule (last 28 days scaled to 14) | 2,315 |
| "Same as last year" adjusted for this year's -8% to -18% | 2,860-3,200 |

Sales usually jump in early December (last year +46% over the prior fortnight). This year is running a little behind last year. I put the estimate at about 2,800. Weekly sales swing a lot (163 to 1,705 units) because of big wholesale orders, so the range is wide.

## Code
```python
d = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
w = d[d.StockCode=='85123A'].set_index('InvoiceDate').Quantity
w['2010-11-25':'2010-12-08'].sum()   # 3482 same window last year
w['2011-10-27':'2011-11-24'].sum()   # 4630 last 28 days
w['2010-10-28':'2010-11-24'].sum()   # 5630 same 28 days last year
```
