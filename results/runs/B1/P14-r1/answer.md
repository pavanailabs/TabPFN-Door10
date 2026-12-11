# Top 10 products for French customers, 25 Nov – 8 Dec 2011

| # | StockCode | Product | Est. units | Last 14d | Last 28d | Last 90d | Same window 2010 |
|---|---|---|---|---|---|---|---|
| 1 | 23084 | Rabbit Night Light | ~720 | 544 | 2080 | 2590 | 0 |
| 2 | 22492 | Mini Paint Set Vintage | ~170 | 144 | 432 | 756 | 72 |
| 3 | 23203 | Jumbo Bag Vintage Doily | ~120 | 55 | 385 | 447 | 0 |
| 4 | 21731 | Red Toadstool LED Night Light | ~115 | 175 | 235 | 511 | 144 |
| 5 | 84879 | Assorted Colour Bird Ornament | ~115 | 208 | 224 | 416 | 0 |
| 6 | 21086 | Set/6 Red Spotty Paper Cups | ~80 | 72 | 216 | 348 | 0 |
| 7 | 21080 | Set/20 Red Retrospot Paper Napkins | ~80 | 72 | 204 | 360 | 12 |
| 8 | 21212 | Pack of 72 Retrospot Cake Cases | ~75 | 96 | 168 | 336 | 24 |
| 9 | 22554 | Plasters in Tin Woodland Animals | ~70 | 36 | 180 | 446 | 36 |
| 10 | 20725 | Lunch Bag Red Retrospot | ~70 | 80 | 160 | 354 | 30 |

Rabbit Night Light is a near-certain #1. Places 6–15 are close together (about 55–80 units each), so the bottom of the list could easily change.

**Why it's a prediction:** the data ends on 24 Nov 2011, and the question asks about the next 14 days, which aren't in the file yet.

**How sure:** this is a judgement estimate, not a model forecast. TabPFN wasn't available in this session, so there's no backtest score and no 80% range. Each estimate is a weighted blend of recent pace: 45% from the last 28 days, 35% from the last 90 days and 20% from the last 14 days, scaled to 14 days. I left out last year's same window because French volume then was much lower (3,931 units in that window, against about 19,700 in the last 28 days), and many of these products didn't exist yet. I also moved Jumbo Bag Pink Polkadot (22386) from 6th to 11th: its volume came from only 4 buyers and it sold nothing in the last 14 days. French orders arrive in lumps (one wholesale order can add hundreds of units), so expect a couple of surprise entries.

**Method:**
```python
f = d[d.Country == 'France']
# units per StockCode over windows ending 2011-11-24
pred = 0.45*last_28d/2 + 0.35*last_90d*14/90 + 0.2*last_14d
```
The full ranking is in `frame/predictions.csv`.
