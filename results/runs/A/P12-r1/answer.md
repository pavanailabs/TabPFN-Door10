# Top-50 customers who probably won't order between 25 Nov and 8 Dec 2011

## Answer
Out of the 50 biggest customers by 2011 spend, **5 probably won't order** in the next two weeks. **3 more are close to even.**

| Spend rank | Customer | 2011 spend | P(order) | Last order | Orders in last 28 days / 91 days |
|---|---|---|---|---|---|
| 7  | 12346 | £77,184 | 4%  | 2011-01-18 | 0 / 0 |
| 20 | 15098 | £39,916 | 5%  | 2011-06-10 | 0 / 0 |
| 18 | 15749 | £44,534 | 6%  | 2011-04-18 | 0 / 0 |
| 39 | 12753 (Japan) | £17,839 | 11% | 2011-11-17 | 1 / 1 |
| 27 | 17404 (Sweden) | £27,710 | 32% | 2011-11-14 | 1 / 3 |
| 15 | 14088 | £48,416 | 42% (close to even) | 2011-11-24 | 4 / 5 |
| 40 | 12731 (France) | £17,824 | 47% (close to even) | 2011-11-16 | 1 / 4 |
| 48 | 14607 | £15,022 | 49% (close to even) | 2011-11-24 | 4 / 11 |

The first three have not ordered for 5 to 10 months. Their 2011 spend came from a few early bulk orders, so they have already dropped out of the regular order pattern. 12753 and 17404 order rarely, about once a quarter. The model expects about 36 of the 50 to order. The full list is in `frame/top50_ranked.csv` and `frame/predictions.csv`.

## Why this is a prediction
The data ends on 2011-11-24. "Next two weeks" means 25 Nov to 8 Dec 2011, which is not in the file, so it has to be forecast. Picking the top 50 by 2011 spend is a lookup in pandas.

## How sure
I tested the method on the last two-week window that can be checked against real orders (28 Oct to 10 Nov 2011):
- It ranked customers reasonably well: AUC 0.78, and 76% of the yes/no calls were right.
- **Low probabilities were reliable.** Of the 5 customers it gave under 30%, 4 really did not order.
- **The 30–50% band was a toss-up.** Only 2 of the 8 customers in that band did not order. Treat 14088, 12731 and 14607 as uncertain, not as lost.

The training rows include all customers. Days-since-last-order and order counts are inputs, but TabPFN does not report which inputs it relied on.

Note: the server reported 21 columns for the test file, but the file has 15. The predictions do follow each customer's own activity closely (rank correlation 0.90 with active days in the last 91 days), so they look like they came from this data.

## Code / spec
```python
d = d[(d.InvoiceDate >= '2011-01-01') & d.CustomerID.notna()]
top50 = (d.Quantity * d.Price).groupby(d.CustomerID).sum().nlargest(50).index
```
`spec.json`: entity `CustomerID`, measure = number of distinct `Invoice`s, target `any`, `predict_from` 2011-11-25, `horizon_days` 14, filter `CustomerID.notna()`, entities = top 50, extra columns StockCode (distinct), Price/Quantity (mean), Country, backtest on.
Run: `tools/frame.py` → TabPFN classification (forecast + backtest) → `tools/answer.py --top 50`.
