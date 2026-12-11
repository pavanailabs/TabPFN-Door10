# Which products sell best in December?

## Answer
December 2009 and December 2010 combined:

**Top 10 by units sold**

| # | StockCode | Product | Units | Dec 2009 | Dec 2010 | Revenue (£) |
|---|---|---|---|---|---|---|
| 1 | 85123A | WHITE HANGING HEART T-LIGHT HOLDER | 10,276 | 6,406 | 3,870 | 28,490 |
| 2 | 21212 | PACK OF 72 RETROSPOT CAKE CASES | 9,110 | 5,004 | 4,106 | 5,249 |
| 3 | 84077 | WORLD WAR 2 GLIDERS ASSTD DESIGNS | 7,898 | 2,703 | 5,195 | 1,724 |
| 4 | 84879 | ASSORTED COLOUR BIRD ORNAMENT | 7,005 | 4,642 | 2,363 | 11,596 |
| 5 | 85099B | JUMBO BAG RED RETROSPOT | 5,922 | 3,771 | 2,151 | 10,721 |
| 6 | 22086 | PAPER CHAIN KIT 50'S CHRISTMAS | 5,816 | 3,362 | 2,454 | 19,377 |
| 7 | 21980 | PACK OF 12 RED RETROSPOT TISSUES | 5,656 | 5,363 | 293 | 1,484 |
| 8 | 21967 | PACK OF 12 SKULL TISSUES | 5,582 | 5,247 | 335 | 1,427 |
| 9 | 16014 | SMALL CHINESE STYLE SCISSOR | 5,569 | 4,540 | 1,029 | 1,787 |
| 10 | 21981 | PACK OF 12 WOODLAND TISSUES | 5,279 | 4,878 | 401 | 1,379 |

Ranks 1 to 6 sold strongly in both years. Ranks 7 to 10 got their totals almost entirely from December 2009 and sold little in 2010, so they are not dependable December sellers.

**Top by revenue:** White Hanging Heart T-light holder (£28.5k), Regency Cakestand 3 Tier (£27.7k, 2010 only), Paper Chain Kit 50's Christmas (£19.4k), then hot water bottles: Tea and Sympathy (£14.4k), Scottie Dog (£13.3k), Red Woolly Hottie (£13.2k) and Chocolate (£12.7k).

## Why a lookup
The question says "December" but gives no year. The data ends on 2011-11-24, so December 2011 isn't in it yet. Full Decembers for 2009 and 2010 are in the file, with trading ending around the 23rd. "Sell best in December" in the present tense asks about a seasonal pattern, so I answered it from those two past Decembers. If you meant **December 2011 specifically**, that is a forecast, and I can run it through TabPFN.

## Code (`dec.py`)
```python
import pandas as pd
df = pd.read_csv("retail_to_2011-11-24.csv", parse_dates=["InvoiceDate"], dtype={"StockCode": str})
d = df[df.InvoiceDate.dt.month == 12].copy()
d["Revenue"] = d.Quantity * d.Price
d["Year"] = d.InvoiceDate.dt.year
desc = d.groupby("StockCode").Description.agg(lambda s: s.mode().iat[0])
g = d.groupby("StockCode").agg(units=("Quantity", "sum"), revenue=("Revenue", "sum"), orders=("Invoice", "nunique"))
yr = d.pivot_table(index="StockCode", columns="Year", values="Quantity", aggfunc="sum").fillna(0)
g = g.join(yr).join(desc)
print(g.sort_values("units", ascending=False).head(10))
print(g.sort_values("revenue", ascending=False).head(10))
```
