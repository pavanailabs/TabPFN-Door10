# Top 20 products by revenue forecast for 25 Nov to 8 Dec 2011

| # | StockCode | Product | Forecast £ | 80% range £ | Same window 2010 £ | Last 28 days £ |
|---|---|---|---|---|---|---|
| 1 | 22086 | PAPER CHAIN KIT 50'S CHRISTMAS | 13,639 | 4,748–21,469 | 8,539 | 25,206 |
| 2 | 22423 | REGENCY CAKESTAND 3 TIER | 10,489 | 3,652–16,511 | 18,142 | 12,356 |
| 3 | 23084 | RABBIT NIGHT LIGHT | 10,182 | 3,545–16,027 | 0 | 29,888 |
| 4 | 22910 | PAPER CHAIN KIT VINTAGE CHRISTMAS | 7,969 | 2,774–12,544 | 4,426 | 11,554 |
| 5 | 85123A | WHITE HANGING HEART T-LIGHT HOLDER | 7,288 | 2,537–11,472 | 8,186 | 13,206 |
| 6 | 79321 | CHILLI LIGHTS | 6,817 | 2,373–10,730 | 6,050 | 10,887 |
| 7 | 84347 | ROTATING SILVER ANGELS T-LIGHT HLDR | 6,659 | 2,318–10,482 | 4,762 | 8,333 |
| 8 | 23355 | HOT WATER BOTTLE KEEP CALM | 6,129 | 2,133–9,648 | 0 | 10,915 |
| 9 | 85099B | JUMBO BAG RED RETROSPOT | 5,928 | 2,064–9,332 | 4,609 | 10,966 |
| 10 | 22114 | HOT WATER BOTTLE TEA AND SYMPATHY | 5,829 | 2,029–9,175 | 6,136 | 8,308 |
| 11 | 84879 | ASSORTED COLOUR BIRD ORNAMENT | 5,317 | 1,851–8,370 | 3,253 | 8,157 |
| 12 | 22112 | CHOCOLATE HOT WATER BOTTLE | 4,968 | 1,729–7,820 | 3,956 | 7,249 |
| 13 | 23284 | DOORMAT KEEP CALM AND COME IN | 4,840 | 1,685–7,619 | 0 | 5,766 |
| 14 | 22197 | SMALL POPCORN HOLDER | 4,769 | 1,660–7,507 | 1,757 | 14,199 |
| 15 | 21137 | BLACK RECORD COVER FRAME | 4,286 | 1,492–6,747 | 4,229 | 5,877 |
| 16 | 23298 | SPOTTY BUNTING | 3,730 | 1,298–5,872 | 0 | 4,205 |
| 17 | 22111 | SCOTTIE DOG HOT WATER BOTTLE | 3,704 | 1,289–5,831 | 3,900 | 4,919 |
| 18 | 23203 | JUMBO BAG VINTAGE DOILY | 3,701 | 1,288–5,826 | 0 | 9,836 |
| 19 | 84029E | RED WOOLLY HOTTIE WHITE HEART. | 3,529 | 1,228–5,555 | 6,354 | 5,016 |
| 20 | 23344 | JUMBO BAG 50'S CHRISTMAS | 3,407 | 1,186–5,364 | 0 | 10,250 |

A product with £0 in the "Same window 2010" column was not sold in that window in 2010 (most of these are new 2011 products).

## Why this is a prediction
The data ends on 24 Nov 2011. The question asks about 25 Nov to 8 Dec 2011 (14 days), which comes after the last date in the file.

## How sure
- **Backtest:** I re-ran the same method on the latest 14-day window held out for checking (28 Oct to 10 Nov 2011). **15 of its predicted top 20 were in the actual top 20**, and its overall ordering of products closely matched the actual order (rank correlation 0.89).
- It beat both simple rules. The average error per product was £79. Repeating last year's figure gave £162, and continuing the last 28 days' pace gave £90.
- The 80% ranges are wide, often about ±60%. About 81% of actual values fell inside them in the backtest. The top 3 or 4 products are clearly ahead of the rest. From about rank 12 down, the forecasts are close together, so the exact order there could easily change.

## Spec (`spec.json`)
```json
{
  "data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate",
  "entity": "StockCode",
  "measure": {"agg": "sum", "expr": "Quantity * Price"},
  "horizon_days": 14, "predict_from": "2011-11-25",
  "target": {"type": "amount"},
  "distinct_cols": ["CustomerID", "Invoice", "Country"],
  "mean_cols": ["Price"], "static_cols": ["Description"],
  "backtest": true
}
```
Run with `python tools/frame.py spec.json --out frame`, then TabPFN regression (forecast + backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 20`. The forecast for every product is in `frame/predictions.csv`.
