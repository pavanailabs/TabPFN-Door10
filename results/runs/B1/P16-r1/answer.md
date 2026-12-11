# Products likely to sell nothing from 25 Nov to 8 Dec 2011

## Answer
**472 of the 3,150 products** sold in the last three months (25 Aug to 24 Nov 2011) are more likely than not to sell **zero units** in the next two weeks (25 Nov to 8 Dec 2011).

- **166 are strong calls (70% or higher).** Most have not sold in 6 or more weeks, or used to sell often and then stopped. Examples: 21179 NO JUNK MAIL METAL SIGN (last sale 74 days ago), 82600 NO SINGING METAL SIGN (49 days), 22336 DOVE DECORATION PAINTED ZINC (42 days), 72816 SET/3 CHRISTMAS DECOUPAGE CANDLES (39 days), 21829 DINOSAUR KEYRINGS ASSORTED (36 days).
- **The other 306 are near-coin-flips (50–70%).** These are mostly slow sellers with only 1–2 sale days in three months.
- Expect about **315 of the 472** to actually sell nothing.

The full ranked list is in `frame/predictions.csv`. For each product it shows the probability, days since the last sale, sale days in the last 91 and 28 days, units in the last 91 days, and units in the same two weeks last year.

## Why this is a prediction
The data ends on 24 Nov 2011, and the question asks about the two weeks after that. Those sales are not in the file yet.

## How sure
- TabPFN was not available, so no model was trained. This is a judgement based on past rates.
- I grouped products by how long ago they last sold and how many days they sold on in the last 91 days. For each group, I checked how often it sold nothing in the next two weeks, using the windows starting 28 Oct and 11 Nov 2011.
- **Backtest:** I took the rates from the 28 Oct window and used them to predict the 11 Nov window. The method flagged 525 products, and 331 of them (63%) really sold nothing. That caught 62% of all 531 products that sold nothing. It ranks a true zero-seller above a product that did sell about 90% of the time.
- The next window runs into the Christmas season, when the store tends to be busy. A few flagged items, especially Christmas ones such as the gift wrap and decoupage candles, may sell again. If anything, treat the list as slightly too long.

## Code
`work/feats.py` builds these inputs for each product at each cut-off date: days since last sale, sale days in the last 91 and 28 days, units, units in the same window last year, and actual units in the next 14 days. `work/judge.py` does the rest:

```python
s = pd.cut(f.days_since, [-1, 6, 13, 27, 41, 200])   # recency bucket
n = pd.cut(f.days_sold_91, [0, 2, 5, 12, 100])       # frequency bucket
rate = past_windows.groupby(cell).zero.mean()        # share that sold nothing next 14 days
now['probability'] = now.cell.map(rate)              # flag if >= 0.5
```
