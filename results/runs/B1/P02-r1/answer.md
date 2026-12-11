# Top 20 products by revenue, 25 Nov – 8 Dec 2011 (forecast)

| # | StockCode | Product | Est. revenue | Same window 2010 | Last 28 days |
|---|---|---|---:|---:|---:|
| 1 | 23084 | Rabbit Night Light | £15,100 | – (new) | £29,900 |
| 2 | 22086 | Paper Chain Kit 50's Christmas | £8,900 | £8,700 | £25,200 |
| 3 | 79321 | Chilli Lights | £8,800 | £6,000 | £10,900 |
| 4 | 85123A | White Hanging Heart T-Light Holder | £7,800 | £10,000 | £13,200 |
| 5 | 22423 | Regency Cakestand 3 Tier | £7,000 | £18,700 | £12,400 |
| 6 | 22114 | Hot Water Bottle Tea and Sympathy | £5,900 | £5,400 | £8,300 |
| 7 | 23355 | Hot Water Bottle Keep Calm | £5,200 | – (new) | £10,900 |
| 8 | 22197 | Small Popcorn Holder | £4,900 | £1,900 | £14,200 |
| 9 | 85099B | Jumbo Bag Red Retrospot | £4,800 | £5,400 | £11,000 |
| 10 | 22910 | Paper Chain Kit Vintage Christmas | £4,800 | £4,500 | £11,600 |
| 11 | 23203 | Jumbo Bag Vintage Doily | £4,600 | – (new) | £9,800 |
| 12 | 84029E | Red Woolly Hottie White Heart | £4,100 | £6,100 | £5,000 |
| 13 | 23581 | Jumbo Bag Paisley Park | £3,900 | – (new) | £7,900 |
| 14 | 22112 | Chocolate Hot Water Bottle | £3,800 | £4,300 | £7,200 |
| 15 | 23344 | Jumbo Bag 50's Christmas | £3,500 | – (new) | £10,300 |
| 16 | 84347 | Rotating Silver Angels T-Light Holder | £3,400 | £4,600 | £8,300 |
| 17 | 21479 | White Skull Hot Water Bottle | £3,000 | £4,200 | £3,900 |
| 18 | 22138 | Baking Set 9 Piece Retrospot | £2,900 | £10 | £5,800 |
| 19 | 23284 | Doormat Keep Calm and Come In | £2,900 | – (new) | £5,800 |
| 20 | 23328 | Set 6 School Milk Bottles in Crate | £2,700 | – (new) | £4,500 |

Places 15–25 are close together (about £2,600–3,500 each), so the bottom of the list could easily swap with near misses such as Love Hot Water Bottle (23356), Traditional Naughts & Crosses (23571) or Black Record Cover Frame (21137).

## Why this is a prediction
The data ends on 24 Nov 2011. The question asks about 25 Nov – 8 Dec 2011, which comes after that, so nothing in the file shows what happened in those two weeks.

## How sure
- **TabPFN was not available in this session, so no model was fitted.** These are my estimates from the data. I took each product's recent pace (half the last 14 days, half the last 28 days scaled to 14 days). Then I adjusted it for the season. Last year, overall revenue in this window was about the same as in the two weeks before it, but Christmas decorations fell 20–60%. So I cut decorations by about 30%. Where a product had sales last year, I also used its own change from last year.
- I checked the plain "last two weeks' pace" rule on last year's same window. It got 14 of the true top 20. Expect roughly that here: about 13–15 of these 20 will be correct, the top 5 are fairly safe, and each revenue figure could be off by ±40%.
- The figures include all countries. Postage and fee codes (POST, DOT, M, etc.) are left out.

## Code
`/tmp/tinsel_look.py` worked out revenue (Quantity × Price) per StockCode for the last 14 and 28 days, the same window in 2010 and the two weeks before it. `/tmp/tinsel_est.py` applied the adjustment:

```python
base = 0.5 * t.l14 + 0.5 * t.l28 / 2
factor = 1.0; factor[christmas_decor] = 0.7
factor[has_last_year] = 0.5*factor + 0.5*(ly / ly_prev14).clip(0.3, 1.8)
prediction = base * factor
```
The full list is in `frame/predictions.csv`.
