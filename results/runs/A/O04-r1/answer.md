# How many hanging heart holders are in the warehouse right now?

**This file can't answer that.** It only records sales: one row per invoice line, with Invoice, StockCode, Description, Quantity, InvoiceDate, Price, CustomerID and Country, from 2009-12-01 to 2011-11-24. It has no stock-on-hand, inventory or goods-received column. Without the opening stock and the deliveries received, sales alone can't tell you what is left in the warehouse.

**Route: out of scope.** The answer isn't in the data, and it isn't something to forecast from the data either, because the file never records stock levels at any point.

**Closest questions the data can answer:**
- How many hanging heart holders (e.g. WHITE HANGING HEART T-LIGHT HOLDER, 85123A) were sold in a given period, such as the last 4 weeks to 2011-11-24?
- How many are we likely to sell over the next 2 weeks? This would be a forecast, and it could help plan stock levels.

Only `python tools/profile.py retail_to_2011-11-24.csv` was run. It showed the file has no inventory column.
