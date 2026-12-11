# Who supplies our paper chain kits?

**This file can't tell us.** It records sales to customers, not purchases from suppliers. None of its columns names a supplier or vendor: Invoice, StockCode, Description, Quantity, InvoiceDate, Price, CustomerID, Country.

**Route: out of scope.** The column the question needs isn't in the data, so it's neither a lookup nor a prediction. To answer it you'd need purchase orders or a product master file that lists suppliers.

**What the data can answer instead** (not answered here): who *buys* the paper chain kits, meaning which customers or countries, and how many units each kit sold. There are six kits: 22083 Retrospot, 22084 Empire, 22085 Skulls, 22086 50's Christmas, 22910 Vintage Christmas, 22911 London.

Code used to find the kits:
```python
d = pd.read_csv('retail_to_2011-11-24.csv', usecols=['StockCode','Description'])
d[d.Description.str.contains('PAPER CHAIN', na=False)].groupby(['StockCode','Description']).size()
```
