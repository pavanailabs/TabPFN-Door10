# Ivory Retro Kitchen Wall Clock: next two weeks (25 Nov – 8 Dec 2011)

**About 40 units**, likely somewhere between 20 and 70.

## Why this is a prediction
The data ends on 24 Nov 2011. "Next two weeks" means 25 Nov – 8 Dec, and none of those sales are in the file yet.

## How sure
Not very sure. The clock (StockCode 23428) is new. Its first sale was on **17 Nov 2011**, so there are only 8 days of history and no sales from last year to compare with.
- 27 units sold over 9 orders in 8 days, about 3.4 a day. At that pace, 14 days gives about 47.
- One order was for 10 units. Without it, the pace is about 2 a day, which gives about 30.
- The Blue (13 units) and Red (16 units) versions launched 20–21 Nov and are also selling steadily. Early December is still busy pre-Christmas trading.

I settled on about 40, between those two paces. One or two bulk orders could easily push it towards 70, which is why the range is wide.

TabPFN was not available, so no model was fitted and no backtest was run. This is a judgement estimate from the recent sales pace.

## Code
```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
m = df[df.Description.str.contains('KITCHEN WALL CLOCK', na=False)]
for d, g in m.groupby('Description'):
    print(d, g.InvoiceDate.min().date(), g.Quantity.sum())
print(m[m.StockCode == '23428'][['InvoiceDate', 'Quantity', 'Price', 'Country']])
```
