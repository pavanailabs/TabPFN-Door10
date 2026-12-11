# Top-50 customers who probably won't order 25 Nov – 8 Dec 2011

## Answer

11 of the 50 biggest 2011 customers probably won't order in the next two weeks:

| CustomerID | 2011 spend (£) | Days since last order | Usual gap (days) | Orders on 25 Nov–8 Dec 2010 | Chance of ordering |
|---|---|---|---|---|---|
| 12346 | 77,184 | 311 | only 1 order | 0 | ~2% |
| 15098 | 39,916 | 168 | only 1 order | 0 | ~3% |
| 15749 | 44,534 | 221 | 97 | 0 | ~5% |
| 12753 (Japan) | 17,839 | 8 | 74 | 0 | ~20% |
| 17404 (Sweden) | 27,710 | 11 | 34 | 0 | ~35% |
| 13081 | 23,847 | 15 | 48 | 1 | ~35% |
| 12731 (France) | 17,824 | 9 | 31 | 0 | ~35% |
| 12931 | 41,879 | 7 | 29 | 0 | ~40% |
| 12678 (France) | 16,278 | 28 | 37 | 1 | ~40% |
| 13881 | 15,760 | 3 | 24 | 1 | ~45% |
| 15838 | 31,713 | 11 | 27 | 1 | ~45% |

- **Lapsed, so worth a win-back call:** 12346, 15098 and 15749. These were big one-off buyers who have gone quiet. 12346's £77k came from a single order in January.
- **Not lapsed, they just order rarely:** the other eight usually go about one to two and a half months between orders. A two-week gap with no order is normal for them.
- **Toss-ups at about 50–55%:** 14680, 16333, 12415, 16684 and 16029. 16029 orders every 8 days on average but has now gone 24 days without an order, which is longer than any gap it has had this year. That is worth watching.

The other 34 customers have ordered recently and usually order every 2–14 days, so they will very likely order.

## Why this is a prediction

The data ends on 2011-11-24. The question asks about 25 Nov – 8 Dec 2011, which has not happened yet in the file.

## How sure

These figures are less reliable than a model's would be. TabPFN was not available, so I fitted no model and ran no backtest. Each probability is my own estimate from four things: how many days since the customer's last order, their usual gap between order days in 2011, how many orders they placed in the last 28 days, and whether they ordered in the same window in 2010. Treat them as a ranking, not as exact percentages. Late November to early December is peak season, so a few of the borderline customers may well order.

All 50 probabilities are in `frame/predictions.csv`.

## Code

`scripts/ctx.py` (run as `python -I -W ignore scripts/ctx.py retail_to_2011-11-24.csv`):

```python
df = pd.read_csv(path, parse_dates=['InvoiceDate']).dropna(subset=['CustomerID'])
df['rev'] = df.Quantity * df.Price
top = df[df.InvoiceDate >= '2011-01-01'].groupby('CustomerID').rev.sum().nlargest(50)
# per customer: distinct order days in 2011, days since last order (as of 2011-11-25),
# median and max gap between order days in 2011, order days in the last 28 days,
# order days on 2010-11-25..2010-12-08
```
