# March 2012 revenue forecast

**About £647,000** for 1–31 March 2012. The 80% range is **£537,000 to £769,000**.

| For context | Revenue |
|---|---|
| March 2011 (calendar month) | £689,834 |
| Same 31-day window last year (3 Mar – 2 Apr 2011) | £671,642 |
| Last 28 days in the data (28 Oct – 24 Nov 2011) | £1,332,620 (autumn peak) |
| Last 91 days vs the same 91 days a year earlier | +5.3% |
| Last 28 days vs the same 28 days a year earlier | +2.2% |

## Why this is a prediction
The data ends on 24 Nov 2011, and March 2012 hasn't happened yet. The forecast is made 97 days ahead, so the business's quiet Q1 has to be projected from history and isn't something the file can show.

## How sure it is
- The model predicts March as a ratio to the same window last year. It came out at 0.96, a little below last year.
- **Backtest:** I re-ran the method as if standing at 8 weekly dates from late May to mid July 2011, forecasting a month about 3 months later. Its forecasts were off by **6.6% on average**.
- **The simplest rule did slightly better:** "same as the same window last year" was off by **5.8%** in the backtest, and it gives **£672,000** for March 2012. Scaling last year by recent growth (+5%) gives £707,000 and did worse (7.8%). All three figures fall within the range above, so a fair summary is **roughly £650k–£700k, most likely just under £700k**.
- **Caveats:**
  - There are only about 2 years of history, so the model has seen only one earlier March as a target.
  - The 8 backtest windows overlap heavily, so treat the error figures as a rough guide.
  - The data has no returns or cancellations (every Quantity is at least 1), so this is gross sales.

## Method
- **Framing:** `work/frame_march.py`. The standard `tools/frame.py` can't handle a gap between the end of the data and the start of the window, so I framed it myself:
  - one row per weekly origin
  - target = revenue in the window [origin+97d, origin+128d) ÷ revenue in the same window 364 days earlier
  - features: same window last year, last 28/91 days of revenue and their year-on-year ratios, target month
  - 47 training rows (origins 2010-08-27 to 2011-07-15); the row to predict uses origin 2011-11-25, so the window is 2012-03-01 to 2012-03-31
- **Backtest:** held out the last 8 origins and trained only on windows that ended before them (21 rows).
- **Scoring:** `work/score.py` compares TabPFN with the simple rules and builds the range. The range comes from the backtest errors, widened to the spread of year-on-year ratios seen in history.
- **Model:** TabPFN regression via the MCP server, 2 calls (forecast and backtest).
