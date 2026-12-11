# CHRISTMAS products: forecast units, 25 Nov – 8 Dec 2011

**Total: about 31,800 units across 126 products** (80% range ≈ 9,300–54,500). Full list: `frame/predictions.csv`.

| StockCode | Product | Forecast | 80% range | Last 14 days | Last 28 days | Same window 2010 |
|---|---|---|---|---|---|---|
| 22086 | PAPER CHAIN KIT 50'S CHRISTMAS | 2,471 | 722–4,231 | 3,802 | 6,753 | 2,407 |
| 22578 | WOODEN STAR CHRISTMAS SCANDINAVIAN | 1,860 | 543–3,184 | 2,861 | 5,009 | 303 |
| 22577 | WOODEN HEART CHRISTMAS SCANDINAVIAN | 1,730 | 505–2,962 | 2,662 | 4,572 | 395 |
| 22910 | PAPER CHAIN KIT VINTAGE CHRISTMAS | 1,373 | 401–2,350 | 2,112 | 3,383 | 1,430 |
| 22952 | 60 CAKE CASES VINTAGE CHRISTMAS | 1,298 | 379–2,222 | 1,997 | 4,079 | 1,353 |
| 23344 | JUMBO BAG 50'S CHRISTMAS | 1,136 | 332–1,945 | 1,748 | 3,698 | new |
| 21810 | CHRISTMAS HANGING STAR WITH BELL | 1,006 | 294–1,721 | 1,547 | 2,852 | 70 |
| 20668 | DISCO BALL CHRISTMAS DECORATION | 960 | 280–1,644 | 1,477 | 3,275 | 1,369 |
| 22579 | WOODEN TREE CHRISTMAS SCANDINAVIAN | 933 | 273–1,598 | 1,436 | 2,670 | 194 |
| 22909 | SET OF 20 VINTAGE CHRISTMAS NAPKINS | 868 | 253–1,486 | 1,335 | 2,444 | 817 |

## Why this is a prediction
The data ends on 24 Nov 2011. The question asks what "will" sell over the "next two weeks" (25 Nov – 8 Dec), and that period is not in the file yet.

## How sure it is
- **Method:** TabPFN was not available, so I didn't fit a model. Each product's forecast is its last 14 days of sales × 0.65. That factor comes from last year: across Christmas products, sales in 25 Nov – 8 Dec 2010 were about 0.63× the two weeks before (median per product 0.62), because demand falls off as wholesale buyers finish stocking up.
- **Check on last year:** this rule, applied to 2010, missed by about 117 units per product on average. Assuming next two weeks = last two weeks missed by about 203, so the rule cut the error by roughly 40%. Products ranked high before the window also ranked high during it (rank correlation 0.73).
- **Uncertainty is wide for single products.** In 2010 the ratio ranged from about 0.19 to 1.11 (10th–90th percentile), which gives the 80% ranges. One large wholesale order can move a product by hundreds of units. The total is more reliable than any one product.
- The forecast leaves out 17 products that didn't sell at all in the last 28 days. Last year's sales are shown for context but were not used directly, because most 2011 lines (the 50's and Vintage ranges) are new or have shifted a lot.

## Code
`xmas.py` builds the inputs (`frame/inputs.csv`). `xmas_pred.py` applies the rule and writes `frame/predictions.csv`:
```python
K = 0.65                      # 2010: window / prior-14-day ratio
prediction = round(K * last14)
low_80, high_80 = round(0.19 * last14), round(1.11 * last14)
```
