# Top 5 products in the Netherlands, 25 Nov – 8 Dec 2011 (forecast)

| # | StockCode | Product | Est. units | Last 28 days | Last 90 days | Same 2 weeks 2010 |
|---|---|---|---|---|---|---|
| 1 | 22492 | MINI PAINT SET VINTAGE | ~350 | 1,152 | 1,728 | 0 |
| 2 | 23084 | RABBIT NIGHT LIGHT | ~300 | 216 | 2,616 | 0 |
| 3 | 22629 | SPACEBOY LUNCH BOX | ~220 | 320 | 920 | 128 |
| 4 | 22630 | DOLLY GIRL LUNCH BOX | ~190 | 192 | 844 | 128 |
| 5 | 22326 | ROUND SNACK BOXES SET OF4 WOODLAND | ~160 | 240 | 624 | 336 |

Next in line: 23077 Doughnut Lip Gloss, 85099B Jumbo Bag Red Retrospot, 23583 Lunch Bag Paisley Park.

## Why this is a prediction
The data ends on 24 Nov 2011. The question asks about the next 14 days, which are not in the file yet.

## How sure
**Low.** Since September, almost every Dutch order has come from one wholesale customer (14646). That customer orders about once a week, in lots of hundreds of units. So one order more or less can change the ranking.
- **Lunch boxes (22629, 22630) and snack boxes (22326):** the most reliable picks. The customer has reordered them about every two weeks, 17, 14 and 13 times since May.
- **Mini paint set (22492) and rabbit night light (23084):** ranked high because each lot is large (about 860 and 560 units). Both have been ordered recently, but not every week, so either one could sell nothing in the window.

No model was trained, and TabPFN was not available in this session, so there is no backtest score. The estimates are my own judgement: the chance of a reorder in the window times the usual lot size, based on order history since May 2011. The full estimate list is in `frame/predictions.csv`.

## Code
`nl.py` (totals per product for the last 28 days, the last 90 days and the same window last year) and `nl2.py` (reorder frequency and lot size since May 2011, filtered to `Country == 'Netherlands'`).
