# Top 20 products by revenue, 25 Nov – 8 Dec 2011 (forecast)

| # | StockCode | Product | Forecast £ | 80% range | Same window 2010 | Last 28 days |
|---|---|---|---|---|---|---|
| 1 | 22423 | REGENCY CAKESTAND 3 TIER | 7,254 | 2,155–13,071 | 18,142 | 12,356 |
| 2 | 84347 | ROTATING SILVER ANGELS T-LIGHT HLDR | 5,168 | 1,535–9,311 | 4,762 | 8,333 |
| 3 | 85123A | WHITE HANGING HEART T-LIGHT HOLDER | 5,051 | 1,500–9,101 | 8,186 | 13,206 |
| 4 | 85099B | JUMBO BAG RED RETROSPOT | 4,633 | 1,376–8,349 | 4,609 | 10,966 |
| 5 | 22086 | PAPER CHAIN KIT 50'S CHRISTMAS | 4,248 | 1,261–7,654 | 8,539 | 25,206 |
| 6 | 22910 | PAPER CHAIN KIT VINTAGE CHRISTMAS | 4,116 | 1,222–7,416 | 4,426 | 11,554 |
| 7 | 22114 | HOT WATER BOTTLE TEA AND SYMPATHY | 3,784 | 1,124–6,818 | 6,136 | 8,308 |
| 8 | 23084 | RABBIT NIGHT LIGHT | 3,614 | 1,073–6,512 | 0 | 29,888 |
| 9 | 21137 | BLACK RECORD COVER FRAME | 3,536 | 1,050–6,371 | 4,229 | 5,877 |
| 10 | 22112 | CHOCOLATE HOT WATER BOTTLE | 3,460 | 1,027–6,234 | 3,956 | 7,249 |
| 11 | 23355 | HOT WATER BOTTLE KEEP CALM | 3,319 | 985–5,980 | 0 | 10,915 |
| 12 | 22111 | SCOTTIE DOG HOT WATER BOTTLE | 3,198 | 950–5,763 | 3,900 | 4,919 |
| 13 | 84879 | ASSORTED COLOUR BIRD ORNAMENT | 2,821 | 837–5,083 | 3,253 | 8,157 |
| 14 | 23344 | JUMBO BAG 50'S CHRISTMAS | 2,720 | 807–4,901 | 0 | 10,250 |
| 15 | 22158 | 3 HEARTS HANGING DECORATION RUSTIC | 2,694 | 800–4,854 | 2,312 | 5,567 |
| 16 | 22138 | BAKING SET 9 PIECE RETROSPOT | 2,582 | 766–4,652 | 10 | 5,842 |
| 17 | 23284 | DOORMAT KEEP CALM AND COME IN | 2,580 | 766–4,649 | 0 | 5,766 |
| 18 | 79321 | CHILLI LIGHTS | 2,532 | 752–4,563 | 6,050 | 10,887 |
| 19 | 84029E | RED WOOLLY HOTTIE WHITE HEART. | 2,434 | 722–4,385 | 6,354 | 5,016 |
| 20 | 47566 | PARTY BUNTING | 2,348 | 697–4,232 | 1,162 | 4,515 |

Revenue means Quantity × Price, all countries. The forecast total for all products in the window is about £588k.

## Why this is a prediction
The data ends on 24 Nov 2011. The 14 days asked about (25 Nov to 8 Dec) are all after that date, so their sales are not in the file yet.

## How sure it is
- **Method:** TabPFN was not available, so I used a scikit-learn gradient boosting model. It was trained on the same per-product tables, built from 28-day snapshots going back to Jan 2010.
- **Backtest:** I ran the same method on the last two-week window the data covers (28 Oct to 10 Nov 2011). It picked **11 of the true top 20**, and its overall product ranking was strong (Spearman 0.88). The 80% ranges contained the actual value for 82% of products.
- **Simple rules:** The model beat "same as last year" by a wide margin (average error £90 vs £162 per product). It only narrowly beat "recent pace", meaning the last 28 days scaled to 14 days (£89 vs £90).
- **Ranking:** The top 4 or 5 are fairly safe. Positions 10–20 are close together and could easily swap with products just outside the list.
- **Caveat:** The model tends to pull extreme recent spikes back toward normal levels. For example, Rabbit Night Light (23084) took in £29.9k in the last 28 days. At that pace it would bring in about £15k in the window, well above the £3.6k forecast. Christmas items such as the paper chain kits could also come in above forecast.

## Spec and code
`spec.json`:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "expr": "Quantity * Price"}, "horizon_days": 14,
 "predict_from": "2011-11-25", "target": {"type": "amount"},
 "distinct_cols": ["CustomerID", "Country"], "mean_cols": ["Price"],
 "static_cols": ["Description"], "backtest": true}
```
Steps:
```
python tools/frame.py spec.json --out frame
python -I scripts/gbm.py raw        # HistGradientBoostingRegressor(max_iter=400, lr=0.05), numeric features only
python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 20
```
A log-target variant was also tried. It did slightly worse in the backtest (10 of the top 20), so it was not used.
