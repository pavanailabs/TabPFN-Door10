# Which October 2011 customers will order again by 8 Dec 2011?

## Answer
1,361 customers with a CustomerID ordered in October 2011. **172 of them have a 50% or higher chance** of ordering between **25 Nov and 8 Dec 2011**. Adding up all 1,361 probabilities gives about **272 expected buyers**. The real number is probably higher (see "How sure").

Top 20 (orders in the same two weeks last year / orders in the last 28 days):

| CustomerID | Probability | Same window last year | Last 28 days |
|---|---|---|---|
| 14606 | 96% | 4 | 8 |
| 17841 | 96% | 6 | 16 |
| 13089 | 95% | 3 | 8 |
| 14527 | 94% | 3 | 5 |
| 15311 | 94% | 5 | 9 |
| 12971 | 94% | 6 | 12 |
| 12748 | 94% | 18 | 35 |
| 13408 | 93% | 3 | 5 |
| 14911 | 93% | 9 | 30 |
| 13798 | 93% | 2 | 5 |
| 14646 | 93% | 6 | 12 |
| 14156 | 91% | 2 | 4 |
| 16422 | 91% | 2 | 4 |
| 16029 | 88% | 3 | 1 |
| 18102 | 88% | 4 | 5 |
| 15039 | 87% | 2 | 4 |
| 13694 | 86% | 1 | 3 |
| 14298 | 86% | 1 | 1 |
| 16684 | 85% | 0 | 2 |
| 17811 | 85% | 1 | 5 |

The full ranked list of 172 is in `answer.json` (`value`). All 1,361 probabilities are in `frame/predictions.csv`.

## Why this is a prediction
The data ends on 24 Nov 2011. The two weeks asked about (25 Nov to 8 Dec) are not in the file yet.

## How sure
- **Ranking is useful but not sharp.** I re-ran the method as if it were 28 Oct 2011 and checked it against the following two weeks, which are in the data. It scored AUC 0.72: if you pick one customer who did order and one who didn't, it ranks the buyer higher about 72% of the time.
- **It under-counts in the run-up to Christmas.** In that check it expected about 203 buyers, but 408 actually ordered. Treat ~272 as a low estimate. Customers just under 50% are also good candidates.
- **Model used:** TabPFN wasn't available in this session, so this uses a scikit-learn gradient-boosting classifier trained on the same table (`tabpfn_calls: 0`).

## Spec / code
`spec.json` (passed to `tools/frame.py`):
- entity: CustomerID (rows without a CustomerID are dropped)
- measure: number of distinct invoices
- target: any order in the window (yes/no)
- window: 14 days starting 2011-11-25
- entities: the 1,361 customers who ordered in October 2011
- extra inputs: StockCode, Price, Quantity, Country
- backtest: on

```
python tools/frame.py spec.json --out frame
python fit_model.py frame          # HistGradientBoostingClassifier -> frame/preds.json, frame/bt_preds.json
python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 20
```
