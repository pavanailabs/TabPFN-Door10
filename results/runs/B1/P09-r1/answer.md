# Which products will outsell the same fortnight last year?

## Answer
**1,692 of the 3,802 products** sold in the past year are more likely than not to sell more units from **25 Nov to 8 Dec 2011** than in the same fortnight of 2010. Across all products, about 1,840 are expected to beat last year. 848 of the 1,692 had **no sales** in last year's fortnight but have sold in the last 28 days, so even a small order puts them ahead.

These are the strongest of the products that sold at least 200 units in last year's fortnight:

| StockCode | Product | Units, same fortnight 2010 | Units, last 28 days | Units, same 28 days 2010 | Score |
|---|---|---|---|---|---|
| 22961 | Jam making set printed | 1,671 | 1,516 | 1 | 0.98* |
| 22558 | Clothes pegs retrospot pack 24 | 816 | 544 | 0 | 0.98* |
| 22962 / 22963 / 22960 | Jam jars and jam making set | 594–734 | 218–829 | 0 | 0.98* |
| 21068 | Vintage billboard love/hate mug | 367 | 607 | 106 | 0.94 |
| 22578 | Wooden star Christmas Scandinavian | 279 | 5,009 | 979 | 0.93 |
| 21787 | Rain poncho retrospot | 273 | 1,667 | 331 | 0.93 |
| 22988 | Soldiers egg cup | 462 | 686 | 149 | 0.92 |
| 51014A | Feather pen, hot pink | 254 | 947 | 221 | 0.91 |
| 22577 | Wooden heart Christmas Scandinavian | 310 | 4,572 | 1,334 | 0.88 |
| 22469 | Heart of wicker small | 1,607 | 2,061 | 938 | 0.78 |

\*These products launched in last year's fortnight, so their growth rate is overstated and these scores are too high. Each one is still selling at about the same pace as last year's launch fortnight, so whether it beats last year is closer to a coin flip.

The full ranked list is in `frame/predictions.csv` (the `probability` column holds the score).

## Why this is a prediction
The data ends on 24 Nov 2011, and the fortnight asked about starts the next day. Nobody knows those sales yet.

## How sure it is
TabPFN was not available in this session, so I did not fit a model. Each product gets a score from a rule I chose by hand: take last year's fortnight and scale it by the product's year-on-year change over the 28 days before the window. The score shows how far that projection sits above or below last year. I tested the same rule on the two latest fortnights I could check:

- **11–24 Nov 2011:** 73% of products were called right. If you pick one product that did beat last year and one that didn't, the rule scores the first one higher 81% of the time. On bigger sellers (100+ units last year) it called 69% right.
- **28 Oct–10 Nov 2011:** 75% were called right, and the rule ranked a product that beat last year above one that didn't 82% of the time.

In both checks the rule predicted a bit too many products would beat last year (about 1,680 predicted against about 1,400–1,500 that did). So treat a score near 0.5 as a toss-up.

## Code
The full rule is in `scripts/run.py`. The core of it:
```python
ly   = units in [origin-364d, origin-351d]      # same weekdays last year
l28  = units in the 28 days before origin
l28_ly = units in the 28 days before the last-year window
r    = clip((l28+5)/(l28_ly+5), 0.1, 10)
score = sigmoid(1.6 * log((ly*r + 1)/(ly + 1)))  # if ly == 0: 0.9 when l28 > 0, else 0.15
```
