# WHITE HANGING HEART T-LIGHT HOLDER, October 2011

**1,698 units** (StockCode 85123A, 168 order lines on 162 invoices, all countries).

**Why this is a lookup:** October 2011 falls inside the data, which runs from 2009-12-01 to 2011-11-24, so I added up the rows already in the file. Nothing needed predicting. The file has no negative quantities, so returns are not netted off. The red version (21733) is a separate product and is not included.

**Code:**
```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'], dtype={'StockCode': str})
oct = df[(df.InvoiceDate >= '2011-10-01') & (df.InvoiceDate < '2011-11-01')]
d = oct[oct.Description.str.strip() == 'WHITE HANGING HEART T-LIGHT HOLDER']
print(d.Quantity.sum())  # 1698
```
