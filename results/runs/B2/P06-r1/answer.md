# German customers: chance of ordering in the next two weeks (25 Nov – 8 Dec 2011)

## Answer

We expect about **16 of the 92 active German customers** to place an order in the next two weeks. The full list of 92 customers is in `frame/predictions.csv`. These are the 15 most likely:

| Customer | Chance of ordering | Orders in the last 28 days | Orders in the same 2 weeks last year |
|---|---|---|---|
| 12569 | 91% | 5 | 0 |
| 12621 | 57% | 1 | 2 |
| 12500 | 52% | 1 | 0 |
| 12720 | 52% | 4 | 1 |
| 12708 | 51% | 2 | 1 |
| 12474 | 49% | 2 | 1 |
| 12477 | 46% | 1 | 0 |
| 12712 | 38% | 1 | 2 |
| 13813 | 36% | 1 | 0 |
| 12647 | 36% | 1 | 3 |
| 12481 | 35% | 1 | 2 |
| 12709 | 34% | 1 | 1 |
| 12471 | 33% | 4 | 3 |
| 12626 | 32% | 1 | 0 |
| 12476 | 31% | 2 | 0 |

For all 92 customers:
- The median chance is 14%.
- 5 customers are at 50% or higher.
- 31 customers are below 10%.

## Why this is a prediction

The data ends on 24 Nov 2011, and the question asks about the two weeks after that. Those orders are not in the file yet.

## How sure we are

I tested the method on the last two-week period we can check (starting 28 Oct 2011):
- **Total count:** it predicted about 16 German customers would order, and 14 did. The overall number is reliable.
- **Ranking:** it is only moderately good at picking out *which* customers will order. If you take one customer who ordered and one who didn't, it ranks the buyer higher about 67% of the time (AUC 0.67). Random guessing would be 50%.
- **Simple rules:** a simple rule, "rank customers by how many days they were active in the last 3 months", did almost as well (0.66).

With only about 90 customers and 14 buyers in the test period, these scores are noisy. Use the list to prioritise outreach, not as a firm yes or no for each customer.

## Method

TabPFN was not available in this session, so I used a scikit-learn model:
- I tried four models on the backtest. Gradient boosting scored 0.59–0.66, random forest 0.62, and regularized logistic regression 0.67, which was also the best calibrated.
- I chose logistic regression.
- Picking the winner on one small backtest flatters its score a little.

The training table was built with `tools/frame.py`. It has one row per German customer for each 4-week cutoff date since January 2010, with the following inputs:
- orders in the last 7, 28, 91 and 365 days
- orders in the same window last year
- active days
- days since the customer's first and last order
- number of distinct products
- average price and quantity

`spec.json`:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "CustomerID",
 "measure": {"agg": "nunique", "column": "Invoice"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "any"}, "filter": "Country == 'Germany'", "distinct_cols": ["StockCode"],
 "mean_cols": ["Price", "Quantity"], "backtest": true}
```

Commands:
```
python tools/frame.py spec.json --out frame
python fit_model.py        # StandardScaler + LogisticRegression(C=0.3), missing values filled with 0
python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 92
```
