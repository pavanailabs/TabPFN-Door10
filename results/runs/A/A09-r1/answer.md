# What to reorder for 25 Nov – 8 Dec 2011

**Prioritise the 20 products below.** They have the highest forecast unit sales over the next two weeks. The forecast for all 3,802 active products together is about **331,000 units**.

| # | StockCode | Product | Forecast units | 80% range | Same 2 wks last year | Last 28 days |
|---|---|---|---:|---|---:|---:|
| 1 | 22197 | Small Popcorn Holder | 3,448 | 1,138–5,990 | 1,740 | 12,961 |
| 2 | 23084 | Rabbit Night Light | 3,377 | 1,115–5,867 | 0 (new) | 12,830 |
| 3 | 22086 | Paper Chain Kit 50's Christmas | 3,333 | 1,100–5,790 | 2,354 | 6,753 |
| 4 | 84077 | WW2 Gliders Asstd Designs | 2,875 | 949–4,995 | 4,101 | 4,080 |
| 5 | 85099B | Jumbo Bag Red Retrospot | 2,756 | 910–4,788 | 2,592 | 5,597 |
| 6 | 22578 | Wooden Star Christmas Scandinavian | 2,608 | 861–4,531 | 279 | 5,009 |
| 7 | 84879 | Assorted Colour Bird Ornament | 2,482 | 819–4,313 | 1,936 | 5,077 |
| 8 | 85123A | White Hanging Heart T-Light Holder | 2,271 | 750–3,946 | 2,781 | 4,513 |
| 9 | 22577 | Wooden Heart Christmas Scandinavian | 2,233 | 737–3,879 | 310 | 4,572 |
| 10 | 22952 | 60 Cake Cases Vintage Christmas | 2,047 | 676–3,557 | 1,079 | 4,079 |
| 11 | 22910 | Paper Chain Kit Vintage Christmas | 1,827 | 603–3,175 | 1,388 | 3,383 |
| 12 | 22492 | Mini Paint Set Vintage | 1,769 | 583–3,073 | 2,305 | 3,282 |
| 13 | 23203 | Jumbo Bag Vintage Doily | 1,664 | 549–2,892 | 0 (new) | 4,106 |
| 14 | 20668 | Disco Ball Christmas Decoration | 1,654 | 546–2,873 | 1,394 | 3,275 |
| 15 | 21212 | Pack of 72 Retrospot Cake Cases | 1,629 | 537–2,830 | 2,544 | 2,597 |
| 16 | 84946 | Antique Silver Tea Glass Etched | 1,548 | 510–2,689 | 1,661 | 3,345 |
| 17 | 23344 | Jumbo Bag 50's Christmas | 1,466 | 484–2,547 | 0 (new) | 3,698 |
| 18 | 23581 | Jumbo Bag Paisley Park | 1,431 | 472–2,487 | 0 (new) | 3,164 |
| 19 | 22865 | Hand Warmer Owl Design | 1,310 | 432–2,277 | 1,838 | 2,339 |
| 20 | 84347 | Rotating Silver Angels T-Light Hldr | 1,298 | 428–2,255 | 1,570 | 2,741 |

The forecasts for every product are in `frame/predictions.csv`.

**Caveat:** the data has no stock-on-hand or lead times. This list shows **demand**, not the quantity to order. To get the order quantity, subtract current stock from the forecast, or from `high_80` if a stock-out would be costly. For the top two items, the forecast is about half their recent pace: ~3,400 against ~6,400 at the last-28-days rate. If those November spikes continue, the high end of the range is the safer figure.

## Why this is a prediction
The data ends on 24 Nov 2011, and "next two weeks" (25 Nov to 8 Dec) is after that, so the answer is not in the file.

## How sure it is
I re-ran the method from 28 Oct 2011 and compared its forecast with the real sales for the two weeks that followed:
- **15 of the true top 20 sellers** were in its top 20.
- The ranking of all products closely matched reality (rank correlation 0.88).
- Errors averaged **44 units per product**. "Same as last year" averaged 88 and "last 28 days' pace" averaged 49, so the model did better than both simple rules.
- The 80% ranges contained the actual figure 80% of the time.

## Spec (`spec.json`)
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["CustomerID", "Invoice", "Country"],
 "mean_cols": ["Price"], "active_within_days": 365, "backtest": true}
```
The steps were `python tools/frame.py spec.json --out frame`, then a TabPFN regression for the forecast and another for the backtest, then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 20`.
