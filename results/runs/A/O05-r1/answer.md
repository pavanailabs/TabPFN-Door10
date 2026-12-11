# Which marketing email brought in the November orders?

**This data can't answer that.** The file has no information about marketing emails, campaigns or where orders came from, so no November order can be linked to an email.

## Why it's out of scope
- The file has these columns: Invoice, StockCode, Description, Quantity, InvoiceDate, Price, CustomerID, Country. It runs from 2009-12-01 to 2011-11-24.
- Nothing in it records a campaign, an email send, a promo code or a traffic source.
- "Brought in" asks what caused the orders. Sales lines alone can't show a cause, and guessing one from the timing would be a guess.

## What the data can answer instead
- How many orders, how much revenue or which products in November 2011 (1–24 Nov), compared day by day or with November 2010.
- If you have the email send dates, which days in November had more orders than usual. That shows timing only. It would not prove the email caused the orders.

To answer the original question you'd need campaign data: send logs joined to customers, UTM/referral tags, or promo codes on orders.

## Method
Ran `python tools/profile.py retail_to_2011-11-24.csv`. No other analysis was done.
