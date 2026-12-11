# GOLDEN REINDEER SNOW GLOBE: units next week

**Can't answer.** This product isn't in `retail_to_2011-11-24.csv`. No description contains "SNOW GLOBE", "SNOWGLOBE" or "GOLDEN", so there is no sales history to forecast from. I haven't guessed a number.

**Route: out of scope.** "Will we sell next week" asks about 25 Nov to 1 Dec 2011, which comes after the last date in the data (24 Nov 2011). That would normally make it a prediction. A prediction still needs the product's past sales, and this product has none in the file.

**Closest questions the data can answer** (these have not been answered yet):
- Units next week for a reindeer product that is in the data, such as 23220 REINDEER HEART DECORATION GOLD, 85033G SET/6 GOLD REINDEER T-LIGHT CANDLES or 23268 SET OF 2 CERAMIC CHRISTMAS REINDEER.
- If the snow globe is sold under a different name or StockCode, give me that code and I can forecast it.

**Check used:**
```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', usecols=['StockCode','Description']).drop_duplicates()
for pat in ['SNOW GLOBE','SNOWGLOBE','GOLDEN','REINDEER']:
    print(pat, df[df.Description.str.contains(pat, case=False, na=False)])
# SNOW GLOBE: 0, SNOWGLOBE: 0, GOLDEN: 0, REINDEER: 15 (none is a snow globe)
```
