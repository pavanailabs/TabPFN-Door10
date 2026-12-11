# How are the heart products doing?

**Heart products are selling less than last year, while the shop as a whole is growing.**

| Heart products (Description contains "HEART") | Now | Same dates last year | Change | Whole shop |
|---|---|---|---|---|
| Year to date (1 Jan–24 Nov 2011), revenue | £742k | £834k | **−11.0%** | +3.4% |
| Year to date, units | 410k | 474k | −13.5% | |
| Last 28 days, revenue | £123k | £131k | **−6.1%** | +5.6% |
| Last 28 days, units | 64.6k | 63.5k | +1.6% | |
| Share of shop revenue (YTD) | 8.6% | 10.0% | | |

- **Main reason for the drop:** the best seller, WHITE HANGING HEART T-LIGHT HOLDER (85123A), took £91k this year against £133k last year (−32%, −£42k). Most of the category's £92k shortfall comes from this one product.
- **Also falling:** BLACK HEART CARD HOLDER, SWEETHEART CERAMIC TRINKET BOX and ZINC METAL HEART DECORATION are each down about £8–9k. RECIPE BOX WITH METAL HEART has no sales this year.
- **Growing:** HEART OF WICKER SMALL is up 74% (+£11k). The new LARGE and SMALL WHITE HEART OF WICKER and HAND WARMER RED LOVE HEART each added about £8k, and SWEETHEART CAKESTAND 3 TIER nearly tripled.
- **Seasonal:** heart products sell most from September to November. November 2011 has £111k so far, with 6 days of the month left in the data. November 2010 finished at £146k.

## Why this is a lookup
The question says "how are they doing", not "will". No period is named and "heart products" is not a column, so it is ambiguous. I read it as recent and year-to-date performance. The data already covers that, so I did not need a forecast. I counted a product as a heart product if its Description contains "HEART", which also catches HEARTS and SWEETHEART (334 descriptions). I measured revenue as Quantity × Price.

## Code
The full code is in `heart.py` (run with `python heart.py`). Core logic:
```python
d = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
d['Revenue'] = d.Quantity * d.Price
d['heart'] = d.Description.str.upper().str.contains('HEART', na=False)
end = pd.Timestamp('2011-11-25'); off = pd.DateOffset(years=1)
# windows: [2011-01-01, end) and [end-28d, end), each vs the same window minus 1 year
# per window: heart revenue, units, orders, share of total revenue; whole-shop revenue change
# per StockCode: YTD revenue vs same period last year, sorted by change
```
