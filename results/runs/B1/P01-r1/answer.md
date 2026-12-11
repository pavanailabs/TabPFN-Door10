# Top 10 products by units, next fortnight (25 Nov – 8 Dec 2011)

| # | StockCode | Product | Forecast units | Last 14 days | Last 28 days | Same window 2010 |
|---|---|---|---|---|---|---|
| 1 | 23084 | Rabbit Night Light | ~5,700 | 6,335 | 12,830 | new item |
| 2 | 22197 | Small Popcorn Holder | ~3,900 | 6,006 | 12,961 | 1,957 |
| 3 | 22086 | Paper Chain Kit 50's Christmas | ~3,000 | 3,802 | 6,753 | 2,407 |
| 4 | 85099B | Jumbo Bag Red Retrospot | ~2,700 | 2,367 | 5,597 | 3,027 |
| 5 | 85123A | White Hanging Heart T-Light Holder | ~2,400 | 2,197 | 4,513 | 3,482 |
| 6 | 22578 | Wooden Star Christmas Scandinavian | ~2,000 | 2,861 | 5,009 | 303 |
| 7 | 84077 | World War 2 Gliders Asstd Designs | ~2,000 | 2,285 | 4,080 | 4,289 |
| 8 | 22577 | Wooden Heart Christmas Scandinavian | ~1,900 | 2,662 | 4,572 | 395 |
| 9 | 20668 | Disco Ball Christmas Decoration | ~1,750 | 1,477 | 3,275 | 1,369 |
| 10 | 23203 | Jumbo Bag Vintage Doily | ~1,700 | 1,772 | 4,106 | new item |

Close behind, around 1,600 each: Paper Chain Kit Vintage Christmas, Antique Silver Tea Glass Etched, Jumbo Bag 50's Christmas and Assorted Colour Bird Ornament.

## Why this is a prediction
The data ends on 24 Nov 2011. The fortnight asked about (25 Nov – 8 Dec) hasn't happened yet.

## How sure
- TabPFN wasn't available in this session, so I didn't fit a model. Each forecast is a hand rule:
  **recent pace** (half the last 14 days plus half of last-28-days ÷ 2) × **a damped seasonal factor**.
  - The seasonal factor is last year's 25 Nov–8 Dec units divided by the pace over the 28 days before that, clipped to 0.3–1.5 and averaged 50/50 with 0.9.
  - Products with no history from last year use 0.9.
- Last year, Christmas decorations slowed sharply into early December. For example, Small Popcorn Holder fell to about 0.36× its November pace. Everyday lines like the Jumbo Bag Red Retrospot and the Hanging Heart held steady or grew. The rule takes this into account, which is why Popcorn Holder drops below Rabbit Night Light.
- **No backtest was possible.** The data starts on 1 Dec 2009, so there is no earlier November to test the seasonal rule against.
- The top 3–5 are fairly safe because they lead by a wide margin. Places 6–15 are close, within a few hundred units of each other, so their order could easily change.
- Large one-off wholesale orders (single lines of 1,000+ units are common) can push any item up or down.

## Code
Context table: `/tmp/tinsel_ctx/ctx.py` (window sums per StockCode). Rule: `/tmp/tinsel_ctx/judge.py`:
```python
recent = 0.5 * t.last14 + 0.5 * t.pace14            # pace14 = last28 / 2
has_ly = t.ly_prior28 >= 200
ratio  = (t.ly_window / (t.ly_prior28 / 2)).clip(0.3, 1.5)
adj    = (0.5 * ratio + 0.5 * 0.9).where(has_ly, 0.9)
t['prediction'] = (recent * adj).round(0)
```
Full ranking for every product: `frame/predictions.csv`.
