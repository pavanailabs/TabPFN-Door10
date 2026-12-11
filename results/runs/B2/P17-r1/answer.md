# Distinct customers ordering 25 Nov – 8 Dec 2011

**About 860 different customers** (80% range roughly 750–1,040).

Context (actual distinct customers per 14 days):

| Window | Customers |
|---|---|
| Last 14 days in data (11–24 Nov 2011) | 999 |
| Same weekdays last year (26 Nov – 9 Dec 2010) | 812 |
| Same calendar dates last year (25 Nov – 8 Dec 2010) | 851 |
| The 14 days before that, last year (12–25 Nov 2010) | 949 |

Last year, distinct customers fell by about 14% from mid-November to the
following two weeks. This year is running about 5–9% ahead of last year.
Both point to roughly 850–880. The forecast does not simply repeat the
recent 999.

## Why it's a prediction
The data ends on 24 Nov 2011. The question asks about 25 Nov – 8 Dec 2011,
which is after the end of the data.

## How sure
- I checked three simple rules on 28 past 14-day windows (May–Nov 2011),
  using true distinct counts:
  - "Same as last year": off by 43 customers on average (7%). This was the best rule.
  - "Last year × recent trend": off by 67 customers on average (11%).
  - "Same as the last 14 days": off by 87 customers on average (14%).
- "Same as last year" has under-forecast the last 6 weeks by 5–10% as 2011
  grew. That is why the answer is raised from 812 to about 860.
- The range comes from how far off the seasonal rule was in those past
  windows.
- About 22% of order lines have no CustomerID. Guest orders are not counted.

## Method notes
- TabPFN was not available in this session, so `tabpfn_calls` = 0.
- I framed the question with `tools/frame.py` (`spec.json`: entity null,
  measure nunique CustomerID, 14-day horizon, predict_from 2011-11-25). I then
  fitted a scikit-learn gradient-boosting model (`fit_gbm.py`) on those
  tables. Its result (779) is **not used**. The frame's labels add up each
  day's distinct customers, so a customer who orders on 3 days counts 3
  times. Its "1,183" for 11–24 Nov is really 999 distinct customers, so the
  model was forecasting a different quantity.
- The final figure comes from `distinct_bt.py`. It counts true distinct
  CustomerIDs per window and backtests the rules above.
