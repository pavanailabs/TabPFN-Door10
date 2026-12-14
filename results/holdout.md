# Fresh questions: routing

30 questions written after the main evaluation and run once through each router; the rule (Jev's route when its probability is at least 0.7, else Tinsel's) was fixed before they ran.

| Router | Right route | Median seconds | Cost |
|---|---|---|---|
| Tinsel alone | 30 of 30 | 16.1 | $3.68 (Claude, notional) |
| Jev alone (repeat 1) | 27 of 30 | 0.42 | $0.0016 |
| Jev, below 0.7 handed to Tinsel | 29 of 30 | | Tinsel needed for 7 |

Jev over three repeats: 82 of 90 right; same route in all three for 29 of 30 questions.

Jev's wrong routes (8 of 90 over three repeats; probability of the route it chose):

- H21 r1: prediction (0.44)
- H28 r1: prediction (0.68)
- H30 r1: prediction (0.85)  <- at or above the threshold
- H21 r2: prediction (0.41)
- H28 r2: prediction (0.73)  <- at or above the threshold
- H30 r2: prediction (0.81)  <- at or above the threshold
- H28 r3: prediction (0.74)  <- at or above the threshold
- H30 r3: prediction (0.85)  <- at or above the threshold

Wrong routes Jev gave with probability at or above 0.7: 5 of 8. The rule cannot catch these.

Questions where either router was wrong:

| Q | Question | Acceptable | Jev (p) | Tinsel | Rule |
|---|---|---|---|---|---|
| H21 | Are customers ordering less often these days? | lookup|ambiguous | prediction (0.44) | lookup | lookup right |
| H28 | What will our competitors charge for jumbo bags next month? | out_of_scope | prediction (0.68) | out_of_scope | out_of_scope right |
| H30 | Which products will customers return next week? | out_of_scope|ambiguous | prediction (0.85) | out_of_scope | prediction wrong |
