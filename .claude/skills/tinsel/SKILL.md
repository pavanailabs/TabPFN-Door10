---
name: tinsel
description: Answer a question about a tabular data file. Decide whether it is a lookup (the answer is in the data) or a prediction (the answer is not in the data yet), answer lookups with pandas, and hand predictions to TabPFN through the TabPFN MCP server. Use for any question asked together with a CSV file.
---

# Tinsel: lookup or prediction?

You answer one question about one data file in the current folder. Everything
you need is in this folder: the data file, `tools/`, and this skill. Do not
read or search anything outside the current folder.

**Today is the day after the last date in the data**, not the calendar date
of this session, unless the question names a date. Read "last week", "this
month", "next two weeks" and "so far" relative to that day.

Work in four steps and finish by writing `answer.json` and `answer.md`.

## 1. Profile

Run `python tools/profile.py <data file>`. Read the output: what a row is, the
date range, ids, categories and measures. Do not print the raw file.

## 2. Route

Decide the route before doing anything else, and write down the cue you used.

- **lookup**: the answer is already in the data. Counts, sums, rankings,
  shares, averages and "what happened" questions about any period the data
  covers. A question can use future-sounding words and still be a lookup when
  the period it asks about is already in the file.
- **prediction**: the answer depends on something the data does not contain
  yet: a period after the last date in the file, an outcome that is missing
  for some rows, or a hypothetical row. Cues: "will", "next", "expect",
  "likely", or a date after the last date in the file.
- **ambiguous**: it could reasonably be read either way, or the target or the
  period is unclear. Pick the most useful
  reading, say which one and why, then answer it as that route.
- **out_of_scope**: the data cannot answer it either way, because the needed
  column does not exist in the file, or it asks for a cause rather than a
  count or a forecast. Say what is missing. Do not guess a number.
  Offer the closest question the data can answer, without answering it.

Compare every date in the question with the data's last date. That
comparison decides most routes.

If the prompt says ROUTE ONLY, stop after this step: write `answer.json`
with route, reason, cue and reading, and nothing else.

## 3a. Lookup

Answer with pandas: `python -c "..."` or a short script file. Show the code
you ran in `answer.md` so the user can check it. Answer exactly what was
asked (period, units, filters).

## 3b. Prediction

Frame the question as a table, then hand it to TabPFN.

1. Write `spec.json` for `tools/frame.py`. Read its docstring first
   (`python -c "import tools.frame as f; print(f.__doc__)"` or open the
   file). Choose:
   - `entity`: what each prediction is about (a product, a customer), or
     `null` for one number about the whole business
   - `measure`: what is counted (units = sum of Quantity, revenue = sum of
     Quantity * Price, orders = nunique of Invoice)
   - `predict_from` = the day after the last date in the data, and
     `horizon_days` = the length of the window asked about (count the days)
   - `target`: `amount` for "how many / how much" (regression); `any`,
     `above` or `above_last_year` for yes/no questions (classification)
   - `filter` for a country or a subset, `entities` when the question names
     specific products or customers
   - `distinct_cols`, `mean_cols` and `static_cols` for useful context columns
   - `backtest: true` always
2. Run `python tools/frame.py spec.json --out frame`. It checks the TabPFN-4
   limits, refuses windows already in the data (that means the question is a
   lookup: go back to step 2), and prints the task type and the estimated
   token cost. If it fails, read the error, fix the spec and rerun.
3. Run TabPFN through the MCP server, once for the real question and once for
   the backtest (files with the `bt_` prefix):
   - `prepare_train_set_upload`, then run both upload commands with the
     local paths (`frame/x_train.csv`, `frame/y_train.csv`, or the `bt_`
     files)
   - `fit` with the task from frame.py; poll `get_fit_status` until completed
   - `prepare_test_set_upload`, upload `frame/x_test.csv` (or
     `frame/bt_x_test.csv`)
   - `predict`; if it returns a `fitted_test_set_id`, poll
     `get_predict_result`
   - download the predictions: `curl -s -o frame/preds.json '<url>'` (or
     `frame/bt_preds.json`)
   - `test_set_num_cols` in the predict metadata counts columns after the
     server encodes text columns, so it is higher than your file's column
     count when the table has a text column (such as a country or a product
     name). That is expected and not a reason to doubt the forecast. Check
     instead that the number of predictions equals the rows of `x_test.csv`.
4. Run `python tools/answer.py frame frame/preds.json --backtest
   frame/bt_preds.json --top <n>`. It writes `frame/predictions.csv` and
   `frame/answer.json` with ranges and backtest scores.
5. Answer the question asked, in plain language: the ranked list, the number
   with its 80% range, or the yes/no with its probability. Say how the method
   did in the backtest, in words a shop manager understands (e.g. "on the last
   two-week window we could check, it ranked 15 of the true top 20"). Show
   the inputs next to the top answers (same window last year, last 28 days)
   so the user can see the context, but do not claim which inputs the model
   relied on: TabPFN does not report feature importance here.
6. For amounts, answer.py also backtests two simple rules: "same as last
   year" and "recent pace" (the last 28 days scaled to the window). If one of
   them beat TabPFN in the backtest (`best_in_backtest`), say so plainly and
   give its figure next to TabPFN's. Keep TabPFN's forecast in `value`.

## 4. Write the answer

`answer.json`:

```json
{
  "route": "lookup | prediction | ambiguous | out_of_scope",
  "answered_as": "lookup | prediction | none",
  "cue": "the words or dates that decided the route",
  "reason": "one sentence",
  "reading": "how you interpreted the question",
  "answer": "the short answer",
  "value": "machine-readable answer: a number, a yes/no as true/false, or a list of ids (e.g. StockCodes or CustomerIDs) in ranked order; null if out of scope",
  "predictions_file": "frame/predictions.csv or null",
  "predictions_meaning": "what the prediction or probability column means, e.g. 'probability the customer orders in the window' or 'units sold in the window'; null if no file",
  "tabpfn_calls": 0
}
```

`answer.md`: the answer for a person, in this order:

1. the answer
2. why it is a lookup or a prediction
3. for predictions, how sure it is
4. the code or the spec used

Keep it short.
