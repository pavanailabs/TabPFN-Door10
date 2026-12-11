# What do customers think of the rabbit night light?

**The data can't answer this.** The file holds sales transactions only (invoice, product, quantity, date, price, customer ID, country). It has no reviews, ratings, comments or return reasons, so there is nothing that records what customers *think*.

**Route: out of scope.** The question asks about opinion. No column in the file measures opinion, and it isn't something we could look up or forecast either. I won't stand in a number for it.

**Closest questions the data can answer** about RABBIT NIGHT LIGHT (StockCode 23084):
- How many units sold, and how did sales change over time?
- How many different customers bought it, and what share bought it again? Repeat buying is a rough sign of satisfaction.
- Which countries buy it most?

**Code used** (to confirm the product exists):
```python
import pandas as pd
d = pd.read_csv('retail_to_2011-11-24.csv', usecols=['StockCode','Description'])
m = d[d.Description.str.contains('RABBIT', case=False) & d.Description.str.contains('LIGHT', case=False)]
print(m.drop_duplicates())   # -> 23084  RABBIT NIGHT LIGHT
```
