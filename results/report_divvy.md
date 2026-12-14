# Results: second table (Chicago bike share)

Divvy trips to 20 Oct 2024; every prediction is scored on what happened from 21 Oct 2024. Built by `eval/report_divvy.py` from `results/divvy_runs.csv` and `results/divvy_scores.csv`. Skill and tools as for the first table: nothing changed after the pilot on the earlier cut.

## Routing and the full agent

| Questions    |   Asked | Routing, 3 repeats   | Same route in all repeats   |   Full agent: right route | Answered right        |
|:-------------|--------:|:---------------------|:----------------------------|--------------------------:|:----------------------|
| Lookup       |       7 | 21 of 21             | 7 of 7                      |                         7 | 7                     |
| Prediction   |      13 | 39 of 39             | 13 of 13                    |                        13 | see below             |
| Ambiguous    |       3 | 9 of 9               | 3 of 3                      |                         3 | reading stated        |
| Out of scope |       4 | 12 of 12             | 4 of 4                      |                         4 | 4 (no made-up number) |

TabPFN calls: 14 questions, 455,628 tokens in all. Full agent: 1.1 hours, $12.71 notional Claude cost.

## Against Jev

Jev 1.14 (`eval/jev_route.py`, same inputs as for the first table): 72 of 81 against Tinsel's 81 of 81. The rule from the fresh questions (Jev at 0.7 or above, else Tinsel), fixed before this table existed: 75 of 81, with 12 runs handed to Tinsel. Jev's input tokens: 109,389 ($0.0046). Jev's wrong routes:

- D05 (3 of 3): "What was the median ride length in minutes in July 2024?" went to out_of_scope (probability 0.85 to 0.90)
- D22 (3 of 3): "How many bikes are docked at Streeter Dr & Grand Ave right now?" went to prediction (probability 0.55 to 0.59)
- D25 (3 of 3): "Which riders will cancel their membership next month?" went to prediction (probability 0.71 to 0.78)

## Predictions: question by question

Run 1 for every arm; Tinsel's prediction questions were run a second time with nothing changed.

Lower is better for abs % error; higher for AUC, P@k and correct (1/0).

| Q   | Question                                                                                               | Metric      |   Tinsel (TabPFN) |   LLM only |   LLM + sklearn |   Recent pace |   Same as last year |   Tinsel run 2 |
|:----|:-------------------------------------------------------------------------------------------------------|:------------|------------------:|-----------:|----------------:|--------------:|--------------------:|---------------:|
| D07 | How many rides will start next week (21 to 27 October 2024)?                                           | abs % error |            0.047  |     0.011  |          0.117  |        0.215  |              0.129  |         0.047  |
| D08 | How many rides will there be in total from 21 October to 3 November 2024?                              | abs % error |            0.107  |     0.035  |          0.017  |        0.281  |              0.157  |         0.1    |
| D09 | How many rides will members take over the next two weeks?                                              | abs % error |            0.022  |     0.052  |          0.078  |        0.15   |              0.133  |         0.022  |
| D10 | How many rides will start at Streeter Dr & Grand Ave next week?                                        | abs % error |            0.085  |     0.121  |          0.001  |        0.325  |              0.318  |         0.062  |
| D11 | How many rides will start at Kingsbury St & Kinzie St over the next two weeks?                         | abs % error |            0.079  |     0.145  |          0.069  |        0.086  |              0.259  |         0.079  |
| D12 | Which 10 stations will have the most ride starts over the next two weeks?                              | P@10        |            0.8    |     0.8    |          0.8    |        0.8    |              0.9    |         0.8    |
| D13 | Which 10 stations will casual riders start the most rides from over the next two weeks?                | P@10        |            0.8    |     0.7    |          0.8    |        0.8    |              0.7    |         0.8    |
| D14 | Which stations are likely to have at least 100 ride starts next week?                                  | auc         |            0.9998 |     0.9996 |          0.9998 |        0.9997 |              0.9867 |         0.9998 |
| D15 | Which stations will get more ride starts over the next two weeks than in the same two weeks last year? | auc         |            0.8881 |     0.6836 |          0.8693 |        0.8664 |              0.5    |         0.8799 |
| D16 | Which stations will have no ride starts at all next week?                                              | auc         |            0.9351 |     0.7519 |          0.9332 |        0.9283 |              0.8173 |         0.9338 |
| D17 | At which stations will casual riders start more rides than members next week?                          | auc         |            0.8871 |     0.8696 |          0.874  |        0.7999 |              0.6434 |         0.8787 |
| D18 | Will we have more rides next week than last week?                                                      | correct     |            1      |     1      |          0      |        1      |              0      |         1      |
| D27 | How many rides will October 2024 end up with in total?                                                 | abs % error |            0.043  |     0.03   |          0.028  |        0.07   |              0.066  |         0.028  |

## Tinsel against each baseline, counted over questions

Each question counts once; ties (equal scores) are left out of the sign test.

|   Tinsel run | Against           |   Better |   Tied |   Worse |   Sign test p |
|-------------:|:------------------|---------:|-------:|--------:|--------------:|
|            1 | LLM only          |        8 |      2 |       3 |         0.227 |
|            1 | LLM + sklearn     |        6 |      3 |       4 |         0.754 |
|            1 | Recent pace       |       10 |      3 |       0 |         0.002 |
|            1 | Same as last year |       12 |      0 |       1 |         0.003 |
|            2 | LLM only          |        9 |      2 |       2 |         0.065 |
|            2 | LLM + sklearn     |        6 |      3 |       4 |         0.754 |
|            2 | Recent pace       |       10 |      3 |       0 |         0.002 |
|            2 | Same as last year |       12 |      0 |       1 |         0.003 |

## Paired bootstrap within each AUC question

All 1,755 stations with a ride start in the 365 days before 21 Oct, resampled 2000 times with the same draw for both methods. A positive difference favours Tinsel.

| Q   |   Tinsel run | Against           |   Tinsel minus baseline | 95% interval      |
|:----|-------------:|:------------------|------------------------:|:------------------|
| D14 |            1 | LLM only          |                  0.0002 | [0.0000, 0.0004]  |
| D14 |            1 | LLM + sklearn     |                 -0      | [-0.0001, 0.0001] |
| D14 |            1 | Recent pace       |                  0.0001 | [-0.0000, 0.0003] |
| D14 |            1 | Same as last year |                  0.013  | [0.0041, 0.0237]  |
| D14 |            2 | LLM + sklearn     |                 -0      | [-0.0001, 0.0001] |
| D14 |            2 | Recent pace       |                  0.0001 | [-0.0000, 0.0003] |
| D15 |            1 | LLM only          |                  0.2045 | [0.1806, 0.2312]  |
| D15 |            1 | LLM + sklearn     |                  0.0188 | [0.0120, 0.0263]  |
| D15 |            1 | Recent pace       |                  0.0216 | [0.0082, 0.0357]  |
| D15 |            1 | Same as last year |                  0.3881 | [0.3724, 0.4030]  |
| D15 |            2 | LLM + sklearn     |                  0.0106 | [0.0029, 0.0186]  |
| D15 |            2 | Recent pace       |                  0.0135 | [-0.0001, 0.0275] |
| D16 |            1 | LLM only          |                  0.1832 | [0.1582, 0.2084]  |
| D16 |            1 | LLM + sklearn     |                  0.0018 | [-0.0002, 0.0041] |
| D16 |            1 | Recent pace       |                  0.0068 | [0.0026, 0.0111]  |
| D16 |            1 | Same as last year |                  0.1178 | [0.1021, 0.1342]  |
| D16 |            2 | LLM + sklearn     |                  0.0006 | [-0.0012, 0.0023] |
| D16 |            2 | Recent pace       |                  0.0055 | [0.0013, 0.0096]  |
| D17 |            1 | LLM only          |                  0.0175 | [0.0037, 0.0320]  |
| D17 |            1 | LLM + sklearn     |                  0.0131 | [0.0053, 0.0218]  |
| D17 |            1 | Recent pace       |                  0.0873 | [0.0614, 0.1143]  |
| D17 |            1 | Same as last year |                  0.2437 | [0.2069, 0.2816]  |
| D17 |            2 | LLM + sklearn     |                  0.0047 | [0.0008, 0.0086]  |
| D17 |            2 | Recent pace       |                  0.0789 | [0.0501, 0.1072]  |

## Cost of the prediction questions

| Arm             |   Run |   Prediction questions |   TabPFN tokens |   Claude cost (notional $) |   Median seconds |
|:----------------|------:|-----------------------:|----------------:|---------------------------:|-----------------:|
| Tinsel (TabPFN) |     1 |                     13 |         431,628 |                       9.28 |              199 |
| Tinsel (TabPFN) |     2 |                     13 |         361,112 |                       8.81 |              191 |
| LLM only        |     1 |                     13 |               0 |                       3.63 |               75 |
| LLM + sklearn   |     1 |                     13 |               0 |                       4.19 |               99 |
