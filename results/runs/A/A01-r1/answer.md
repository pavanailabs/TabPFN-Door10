# Big sellers this Christmas (25 Nov – 24 Dec 2011)

## Answer

These are the forecast top 10 products by units sold, across all countries:

| # | StockCode | Product | Forecast units | 80% range | Same window last year | Last 28 days |
|---|---|---|---|---|---|---|
| 1 | 22197 | Small Popcorn Holder | 5,120 | 2,250 – 10,230 | 3,116 | 12,961 |
| 2 | 23084 | Rabbit Night Light | 5,090 | 2,240 – 10,170 | 0 (new) | 12,830 |
| 3 | 22086 | Paper Chain Kit 50's Christmas | 4,490 | 1,970 – 8,960 | 3,358 | 6,753 |
| 4 | 84077 | World War 2 Gliders Asstd Designs | 4,220 | 1,850 – 8,420 | 5,537 | 4,080 |
| 5 | 85099B | Jumbo Bag Red Retrospot | 4,080 | 1,790 – 8,150 | 3,325 | 5,597 |
| 6 | 85123A | White Hanging Heart T-Light Holder | 3,500 | 1,540 – 6,990 | 4,746 | 4,513 |
| 7 | 84879 | Assorted Colour Bird Ornament | 3,480 | 1,530 – 6,960 | 2,791 | 5,077 |
| 8 | 23203 | Jumbo Bag Vintage Doily | 2,790 | 1,230 – 5,570 | 0 (new) | 4,106 |
| 9 | 22578 | Wooden Star Christmas Scandinavian | 2,700 | 1,180 – 5,380 | 332 | 5,009 |
| 10 | 22492 | Mini Paint Set Vintage | 2,680 | 1,180 – 5,340 | 2,968 | 3,282 |

Small Popcorn Holder and Rabbit Night Light are essentially tied for first. Both are running at about 13,000 units a month right now. Rabbit Night Light is a new product this year.

## Why this is a prediction

The data ends on 24 Nov 2011, so the Christmas run-up hasn't happened yet in this file. I took "this Christmas" to mean the 30 days from 25 Nov to 24 Dec.

## How sure the forecast is

- **The ranking is fairly reliable.** I tested the method on the last window I could check (from 30 Sep 2011). Its overall product ranking agreed closely with what actually sold (rank correlation 0.90), and it got 5 of the true top 10.
- **The unit counts are rough.** On a typical product the forecast was off by about 73 units, roughly 48% of volume. The 80% ranges held the true value 80% of the time.
- **It beat the simple rules.** Repeating last year's figure was off by about 150 units per product, and continuing the recent pace was off by about 87. The forecast was off by about 73.
- **Totals may come in on the low side.** The forecasts are well below the current pace for the hottest items. Some drop is expected: last year the Christmas window sold about 28% fewer units per day than the 28 days before it. But the forecast drops further than that, and TabPFN tends not to predict values bigger than ones it has already seen. So trust the order more than the exact numbers, and treat the high end of the range as realistic for the top two.

## Method

`spec.json` was passed to `tools/frame.py`, and the result was run through TabPFN regression twice: once for the forecast and once for the backtest.

```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 30, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["CustomerID", "Invoice", "Country"], "mean_cols": ["Price"],
 "backtest": true}
```

Then: `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 10`. Forecasts for all 3,802 products are in `frame/predictions.csv`.
