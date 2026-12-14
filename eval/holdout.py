"""Score the fresh routing questions (eval/questions_holdout.csv).

The rule under test was fixed before these questions were run, from the
main question set: keep Jev's route when its probability for that route is at
least THRESHOLD, otherwise use Tinsel's route. Tinsel routes each question
once (repeat 1), Jev three times; the rule pairs Jev's repeat 1 with Tinsel.

  python eval/run.py --route-only --questions eval/questions_holdout.csv --runs results/holdout_runs.csv
  python eval/jev_route.py --questions eval/questions_holdout.csv --out results/holdout_jev.csv
  python eval/holdout.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
THRESHOLD = 0.7


def main():
    q = pd.read_csv(ROOT / "eval" / "questions_holdout.csv").set_index("id")
    t = pd.read_csv(RES / "holdout_runs.csv", dtype={"repeat": str})
    j = pd.read_csv(RES / "holdout_jev.csv", dtype={"repeat": str})
    t["ok"] = t.route_ok.astype(str) == "True"
    j["ok"] = j.route_ok.astype(str) == "True"
    j["p"] = j.apply(lambda r: r["p_" + r.route], axis=1)
    m = j[j.repeat == "1"].merge(t[t.repeat == "1"][["id", "route", "ok", "seconds", "claude_cost_usd"]],
                                on="id", suffixes=("_jev", "_tinsel"))
    assert len(m) == len(q), f"only {len(m)} of {len(q)} questions have both routes"
    hand = m.p < THRESHOLD
    m["rule_route"] = m.route_jev.where(~hand, m.route_tinsel)
    m["rule_ok"] = m.ok_jev.where(~hand, m.ok_tinsel)
    n = len(m)
    out = ["# Fresh questions: routing", "",
           f"{len(q)} questions written after the main evaluation and run once through each router; "
           f"the rule (Jev's route when its probability is at least {THRESHOLD}, else Tinsel's) was fixed "
           "before they ran.", "",
           "| Router | Right route | Median seconds | Cost |", "|---|---|---|---|",
           f"| Tinsel alone | {int(m.ok_tinsel.sum())} of {n} | {pd.to_numeric(m.seconds_tinsel).median():.1f} "
           f"| ${pd.to_numeric(m.claude_cost_usd).sum():.2f} (Claude, notional) |",
           f"| Jev alone (repeat 1) | {int(m.ok_jev.sum())} of {n} | {m.seconds_jev.median():.2f} "
           f"| ${j[j.repeat == '1'].input_tokens.sum() * 0.042 / 1e6:.4f} |",
           f"| Jev, below {THRESHOLD} handed to Tinsel | {int(m.rule_ok.sum())} of {n} | | "
           f"Tinsel needed for {int(hand.sum())} |", "",
           f"Jev over three repeats: {int(j.ok.sum())} of {len(j)} right; same route in all three for "
           f"{int((j.groupby('id').route.nunique() == 1).sum())} of {j.id.nunique()} questions.", ""]
    jw = j[~j.ok]
    out += [f"Jev's wrong routes ({len(jw)} of {len(j)} over three repeats; probability of the route it chose):", ""]
    out += [f"- {r.id} r{r.repeat}: {r.route} ({r.p:.2f}){'  <- at or above the threshold' if r.p >= THRESHOLD else ''}"
            for r in jw.itertuples()]
    out += ["", f"Wrong routes Jev gave with probability at or above {THRESHOLD}: {int((jw.p >= THRESHOLD).sum())} "
            f"of {len(jw)}. The rule cannot catch these.", ""]
    rows = m.assign(question=m.id.map(q.question), acceptable=m.id.map(q.acceptable_routes))
    rows = rows[~(rows.ok_jev & rows.ok_tinsel)]
    if len(rows):
        out += ["Questions where either router was wrong:", "",
                "| Q | Question | Acceptable | Jev (p) | Tinsel | Rule |", "|---|---|---|---|---|---|"]
        for r in rows.itertuples():
            out.append(f"| {r.id} | {r.question} | {r.acceptable} | {r.route_jev} ({r.p:.2f}) | "
                       f"{r.route_tinsel} | {r.rule_route} {'right' if r.rule_ok else 'wrong'} |")
        out.append("")
    (RES / "holdout.md").write_text("\n".join(out))
    print("\n".join(out))


if __name__ == "__main__":
    main()
