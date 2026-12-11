# Revenue in March 2012

**Forecast: about 672,000** (80% range roughly **648,000 to 787,000**), in the currency of the `Price` column (probably GBP).

For context:
- March 2011 (calendar month): 689,834
- March 2010: 761,706
- Same 31 days a year earlier, aligned by weekday (3 Mar to 2 Apr 2011): 671,642. This is the forecast.
- Last 91 days are up 5% on the same period a year earlier. "Last year × that growth" gives 707,000.

The range leans upward. In the backtest, "same as last year" came in under the actual figure by 7% on average, so a growth-adjusted figure of about 720,000 is also plausible.

## Why this is a prediction
The data ends on 2011-11-24. March 2012 starts 97 days later, so its revenue isn't in the file.

## How sure
- **Method:** "Same 31 days last year." This simple seasonal rule did better than "last year × recent growth" when I backtested both on the 20 windows I could check (97 days ahead, windows starting June to Oct 2011):
  - "Same 31 days last year" was off by 9% on average.
  - "Last year × recent growth" was off by 12% on average.
- **Why no fitted model:** with only two years of history, there are just 20 labelled 97-day-ahead examples, and none of them is a March. A machine-learning model trained on that would not be credible, so I used the rule that did best. TabPFN was not available, and I made no TabPFN calls.
- **Caveats:**
  - March is harder to forecast than the backtest suggests. March 2011 fell 9% from March 2010, while the second half of 2011 grew.
  - The file has no negative quantities, so this is gross sales before returns.

## Code
`forecast.py` (excerpt):
```
s = daily revenue (Quantity * Price), 2009-12-01 .. 2011-11-24
GAP, H = 97, 31                       # 2011-11-25 -> 2012-03-01, 31 days
same_window_ly = revenue in [ws-364d, ws-364d+31d)   # = 671,642 for ws = 2012-03-01
# backtest: every weekly origin whose 97-day-ahead window is fully observed (20 windows)
# 80% range = forecast / (1 + 90th / 10th percentile of backtest relative error)
```
Details: `frame/forecast_meta.json`.
