# Top 50 customers (by 2011 spend) who probably won't order between Nov 25 and Dec 8, 2011

**9 of the 50 probably won't order.** I'm listing them from least likely to order to most likely:

| Customer | 2011 spend rank | 2011 spend | Chance they order | Days since last order | Orders in last 28 days | Orders in same 2 weeks last year | Country |
|---|---|---|---|---|---|---|---|
| 12346 | 7 | £77,184 | 4% | 311 | 0 | 0 | UK |
| 15098 | 20 | £39,917 | 5% | 168 | 0 | 0 | UK |
| 15749 | 18 | £44,534 | 6% | 221 | 0 | 0 | UK |
| 12753 | 39 | £17,839 | 13% | 8 | 1 | 0 | Japan |
| 17404 | 27 | £27,710 | 35% | 11 | 1 | 0 | Sweden |
| 16333 | 32 | £25,080 | 38% | 22 | 1 | 0 | UK |
| 14088 | 15 | £48,416 | 40% | 1 | 4 | 0 | UK |
| 14607 | 48 | £15,022 | 42% | 1 | 4 | 0 | UK |
| 12731 | 40 | £17,824 | 45% | 9 | 1 | 0 | France |

- **The top three are clear cases.** They spent heavily earlier in 2011 and then stopped ordering, 5 to 10 months ago. For your biggest spenders, these look like lost customers, not a short pause.
- **12753 (Japan)** orders rarely, and it ordered 8 days ago. Another order this soon is unlikely.
- **The other five are near coin-flips (35–45%).** Customers 14088 and 14607 both ordered yesterday, so they are active accounts. The model rates them below 50% for this particular window.
- Three more customers are right at the line (49–47%): 13081, 12678 and 12901. The other 38 will probably order, most of them with a 75%+ chance. In total we expect about 34 or 35 of the 50 to order.

## Why this is a prediction
The data ends on Nov 24, 2011, and the question is about the next 14 days (Nov 25 to Dec 8). Those orders aren't in the file yet.

## How sure we are
I tested the method on the last two-week period we can check: the window starting Oct 28, using only data from before that date.
- When it said "will order" or "won't order", it was right for 37 of the 50 customers (74%).
- Its ranking of who was more likely to order was decent (AUC 0.76).
- It was a bit too pessimistic. It expected about 30 customers to order, and 39 actually did. So a few of the coin-flip names will probably end up ordering.

The three long-inactive customers are the safest calls. Read the 35–45% group as "worth a check-in call", not a firm no.

## How it was done
The top 50 come from 2011 revenue (Quantity × Price, Jan 1 to Nov 24, rows with a known CustomerID):
```python
d = df[(df.InvoiceDate.dt.year==2011) & df.CustomerID.notna()]
top = (d.Quantity*d.Price).groupby(d.CustomerID).sum().nlargest(50)
```
Then I made the forecast with TabPFN (a classification model), using this setup (`spec.json`):
```json
{"entity":"CustomerID","measure":{"agg":"nunique","column":"Invoice"},
 "horizon_days":14,"predict_from":"2011-11-25","target":{"type":"any"},
 "entities":["<top 50 ids>"],"distinct_cols":["StockCode"],"mean_cols":["Price"],
 "static_cols":["Country"],"backtest":true}
```
The model trains on every customer's history: one row per customer for each 4-week starting point since 2010, about 85k rows in all. All 50 probabilities are in `frame/predictions.csv`.
