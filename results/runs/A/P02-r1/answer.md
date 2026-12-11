# Top 20 products by revenue, 25 Nov – 8 Dec 2011 (forecast)

| # | StockCode | Product | Forecast £ | 80% range £ | Same window 2010 £ | Last 28 days £ |
|---|---|---|---|---|---|---|
| 1 | 22086 | Paper Chain Kit 50's Christmas | 12,066 | 3,792 – 20,966 | 8,539 | 25,206 |
| 2 | 22423 | Regency Cakestand 3 Tier | 11,327 | 3,560 – 19,682 | 18,142 | 12,356 |
| 3 | 23084 | Rabbit Night Light | 10,896 | 3,424 – 18,933 | 0 (new) | 29,888 |
| 4 | 85123A | White Hanging Heart T-Light Holder | 7,255 | 2,280 – 12,607 | 8,186 | 13,206 |
| 5 | 22910 | Paper Chain Kit Vintage Christmas | 6,710 | 2,108 – 11,660 | 4,426 | 11,554 |
| 6 | 23284 | Doormat Keep Calm and Come In | 5,901 | 1,854 – 10,254 | 0 (new) | 5,766 |
| 7 | 23355 | Hot Water Bottle Keep Calm | 5,880 | 1,847 – 10,217 | 0 (new) | 10,915 |
| 8 | 85099B | Jumbo Bag Red Retrospot | 5,618 | 1,765 – 9,763 | 4,609 | 10,966 |
| 9 | 79321 | Chilli Lights | 5,560 | 1,747 – 9,662 | 6,050 | 10,887 |
| 10 | 84879 | Assorted Colour Bird Ornament | 5,299 | 1,665 – 9,208 | 3,253 | 8,157 |
| 11 | 84347 | Rotating Silver Angels T-Light Hldr | 5,164 | 1,622 – 8,973 | 4,762 | 8,333 |
| 12 | 22197 | Small Popcorn Holder | 5,005 | 1,573 – 8,698 | 1,757 | 14,199 |
| 13 | 22114 | Hot Water Bottle Tea and Sympathy | 4,940 | 1,552 – 8,584 | 6,136 | 8,308 |
| 14 | 22112 | Chocolate Hot Water Bottle | 4,300 | 1,351 – 7,473 | 3,956 | 7,249 |
| 15 | 23203 | Jumbo Bag Vintage Doily | 3,942 | 1,238 – 6,850 | 0 (new) | 9,836 |
| 16 | 22138 | Baking Set 9 Piece Retrospot | 3,923 | 1,232 – 6,816 | 10 | 5,842 |
| 17 | 47566 | Party Bunting | 3,893 | 1,223 – 6,765 | 1,162 | 4,515 |
| 18 | 23298 | Spotty Bunting | 3,885 | 1,220 – 6,751 | 0 (new) | 4,205 |
| 19 | 23344 | Jumbo Bag 50's Christmas | 3,678 | 1,155 – 6,391 | 0 (new) | 10,250 |
| 20 | 21137 | Black Record Cover Frame | 3,322 | 1,043 – 5,772 | 4,229 | 5,877 |

The full forecast for all 3,802 active products is in `frame/predictions.csv`.

## Why this is a prediction
The data ends on 24 Nov 2011. The window asked about (25 Nov – 8 Dec 2011, 14 days) starts the next day, so none of it is in the file yet and it has to be forecast.

## How sure it is
- **Backtest** (the window starting 28 Oct 2011, held out): 10 of the model's top 20 were in the true top 20. Its overall ordering of products was strong (rank correlation 0.88). The typical error per product was about £84.
- TabPFN beat both simple rules. "Same as last year" was off by about £162 per product and "recent pace" (last 28 days scaled to 14 days) by about £90.
- The 80% ranges are wide, roughly ±70% for the top items. In the backtest, 81% of actual values fell inside their range. The top few products look fairly safe. Places 10–20 are close together and could easily swap with products just outside the list.
- Revenue is gross sales. The file contains only positive quantities, so returns are not netted off.

## Spec used (`spec.json`)
```json
{
  "data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate",
  "entity": "StockCode",
  "measure": {"agg": "sum", "expr": "Quantity * Price"},
  "horizon_days": 14, "predict_from": "2011-11-25",
  "target": {"type": "amount"},
  "distinct_cols": ["CustomerID", "Invoice", "Country"],
  "mean_cols": ["Price"],
  "backtest": true
}
```
Run: `python tools/frame.py spec.json --out frame` → TabPFN regression (forecast + backtest) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 20`.
