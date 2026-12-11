# Top seller last month, and next week

## Answer

**Last month (October 2011):** the top product by units was **84077 WORLD WAR 2 GLIDERS ASSTD DESIGNS**, with 8,084 units. Next came 23084 RABBIT NIGHT LIGHT (6,323) and 22197 SMALL POPCORN HOLDER (5,903).

**Next week (25 Nov – 1 Dec 2011):** **probably not.** The forecast ranks the gliders **5th**. Its sales were bunched into a few large orders (58 orders in October), and it slowed down in November. The forecast leader is the Christmas-season items:

| Rank | Product | Forecast units | 80% range | Last 28 days | Same week last year |
|---|---|---|---|---|---|
| 1 | 22197 SMALL POPCORN HOLDER | ~2,000 | 400–3,550 | 12,961 | 724 |
| 2 | 22086 PAPER CHAIN KIT 50'S CHRISTMAS | ~1,870 | 370–3,320 | 6,753 | 1,314 |
| 3 | 23084 RABBIT NIGHT LIGHT | ~1,800 | 360–3,190 | 12,830 | 0 (new) |
| 4 | 22578 WOODEN STAR CHRISTMAS SCANDINAVIAN | ~1,560 | 310–2,770 | 5,009 | 212 |
| 5 | 84077 WORLD WAR 2 GLIDERS | ~1,560 | 310–2,770 | 4,080 | 3,606 |

The data also points the same way. In the last 7 days in the file, the popcorn holder sold the most (3,233 units), the rabbit night light was second (2,152) and the gliders were not in the top 8.

## Why lookup + prediction

The data ends on 2011-11-24. October is in the file, so that part is a lookup. "Next week" (25 Nov – 1 Dec) is not in the file yet, so that part is a forecast. I used TabPFN for the forecast.

## How sure

- The top 3 are close, and their ranges overlap a lot. "Popcorn holder first" is a lean, not a certainty. The gliders falling out of first place is the more solid conclusion.
- **Backtest on the last 7-day window I could check (from 28 Oct 2011):** 5 of the method's top 10 were in the actual top 10. Its ranking of all products closely matched the real order (rank correlation 0.84). It was more accurate than "same as last year" and slightly more accurate than "recent pace" (average error 24.9 units per product, against 44.7 and 26.5). The 80% ranges contained the true value 81% of the time.

## Code / spec

Lookup (`lookup.py`, run as `python lookup.py retail_to_2011-11-24.csv`):

```python
import pandas as pd, sys
d = pd.read_csv(sys.argv[1], parse_dates=['InvoiceDate'])
for a, b in [('2011-10-01', '2011-11-01'), ('2011-10-25', '2011-11-25'), ('2011-11-18', '2011-11-25')]:
    m = d[(d.InvoiceDate >= a) & (d.InvoiceDate < b)]
    g = (m.groupby('StockCode')
          .agg(units=('Quantity', 'sum'), desc=('Description', 'first'), orders=('Invoice', 'nunique'))
          .sort_values('units', ascending=False))
    print(a, '->', b); print(g.head(8).to_string())
```

Forecast (`spec.json` → `tools/frame.py` → TabPFN regression → `tools/answer.py --top 10`):

```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 7, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["CustomerID", "Country"],
 "mean_cols": ["Price"], "backtest": true}
```
