# Tinsel: a predictive agent that knows when to call TabPFN

Advent of TabPFN-4, door 10 (Best Predictive Agent).

Ask Tinsel a question about a table. It decides whether the answer is
already in the data (a lookup, answered with pandas) or not yet (a
prediction, handed to TabPFN-4 through the TabPFN MCP server), says why,
and answers. Predictions come with an 80% range and a backtest that shows how
well the same method did on the last window it could check.

```
$ ./tinsel ask data/retail_to_2011-11-24.csv "How many units of WHITE HANGING HEART T-LIGHT HOLDER did we sell in October 2011?"
-> lookup: the period is in the data. 1,698 units (pandas code shown)

$ ./tinsel ask data/retail_to_2011-11-24.csv "Which 10 products will sell the most units over the next two weeks?"
-> prediction: the data ends on 24 Nov 2011. Ranked list with 80% ranges,
   backtest scores, and the spec used
```

## How it decides

Tinsel is a Claude Code skill (`.claude/skills/tinsel/SKILL.md`) plus three
small Python tools. Each question runs headless Claude Code in a fresh
folder that holds only the data file, `tools/` and the skill.

1. **Profile** (`tools/profile.py`): columns, types and the date range.
2. **Route**: lookup, prediction, ambiguous (state the reading, then answer)
   or out of scope (say what column is missing). The main cue is whether the
   period asked about comes after the last date in the file. "Today" is the
   day after the data ends.
3. **Lookup**: pandas, with the code shown.
4. **Prediction**: the agent writes a short task spec (what each prediction
   is about, what is counted, the window, regression or classification).
   `tools/frame.py` turns the event log into a training table with one row per
   entity per origin date: features from before each origin, the label from
   the window after it. It checks TabPFN-4's limits, refuses windows already in
   the data (those are lookups), and prints the token estimate. The agent then
   calls the TabPFN MCP server: upload, fit and predict, once for the question
   and once for a backtest that holds out the latest labelled window.
   `tools/answer.py` turns the raw predictions into the answer, with 80%
   ranges from the backtest errors.

The MCP server reports `billing_model_version: "v4"` in every prediction, so
the answers come from TabPFN-4. (Its docs page still says TabPFN-3.5-Plus.)

## Data

[Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii)
(UCI, CC BY 4.0): every sales line of a UK online gift shop from 1 Dec 2009
to 9 Dec 2011. `src/data.py` downloads it, drops cancellations, returns and
non-product lines (postage, fees, vouchers), and writes the agent's file
`data/retail_to_2011-11-24.csv`. Tinsel sees sales up to 24 Nov 2011 and is
asked about the two weeks that follow, which are in the full data, so every
answer can be checked.

The data has no stock levels, so "which toys will run out?" is out of scope.
Tinsel says so instead of guessing.

## Run it

Needs Claude Code (logged in), [uv](https://docs.astral.sh/uv/), and a Prior
Labs API key from [platform.priorlabs.ai](https://platform.priorlabs.ai).

```
echo "TABPFN_TOKEN=..." > .env
make setup data
./tinsel ask data/retail_to_2011-11-24.csv "your question"
```

## Evaluation

TODO after the runs.

## Hardware

Prior Labs API (TabPFN MCP server) for TabPFN; Claude Code (Opus 5.5) for the
agent; client machine: MacBook Pro, Apple M5 Pro, 64 GB.

## Licence

Apache-2.0. The data is CC BY 4.0 (Chen, D. (2012). Online Retail II. UCI
Machine Learning Repository).
