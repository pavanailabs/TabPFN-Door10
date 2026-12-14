"""Run the question set through Tinsel, one question at a time, resumably.

    python eval/run.py --route-only --repeats 3          # routing only, no TabPFN tokens
    python eval/run.py --arm A                            # full answers with TabPFN
    python eval/run.py --arm B1 --kind prediction         # baselines on the prediction questions
    python eval/run.py --arm A --dry-run                  # what would run, and the token estimate

Every run appends one row to results/runs.csv (with the git commit of the
skill and tools) and keeps its transcript and answer in results/runs/. A run
already in runs.csv is skipped. The run stops before going over the TabPFN
token cap for this door.
"""

import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from tinsel import ask, env_file, tokens_used  # noqa: E402

DATA = ROOT / "data" / "retail_to_2011-11-24.csv"
RUNS = ROOT / "results" / "runs.csv"
CAP = 4_200_000           # TabPFN tokens for door 10 (3M, 3.5M on 2026-12-11, 4.2M on 2026-12-14 for the second table)
ACCOUNT_BEFORE = 33_653_769  # account usage when door 10 started (2026-12-11); no other door spends meanwhile
PER_PREDICTION = 60_000   # per question answered as a prediction (forecast + backtest); dev runs: 24k-94k
FIELDS = ["id", "kind", "arm", "repeat", "route_only", "route", "answered_as", "gold_route", "acceptable",
          "route_ok", "seconds", "turns", "claude_cost_usd", "tabpfn_tokens", "model", "commit",
          "outside_access", "exit_code", "out"]


def commit():
    dirty = subprocess.run(["git", "status", "--porcelain", "--", "tools", ".claude", "src/tinsel.py"],
                           cwd=ROOT, capture_output=True, text=True).stdout.strip()
    if dirty:
        sys.exit("tools/, the skill or src/tinsel.py have uncommitted changes: commit them before an eval run")
    return subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True,
                          text=True).stdout.strip()


def done():
    if not RUNS.exists():
        return set()
    rows = list(csv.DictReader(open(RUNS)))
    return {(r["id"], r["arm"], r["repeat"], r["route_only"]) for r in rows}


def door_spent():
    return tokens_used(env_file()["TABPFN_TOKEN"]) - ACCOUNT_BEFORE


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", default="A", choices=["A", "B1", "B2"])
    ap.add_argument("--route-only", action="store_true")
    ap.add_argument("--repeats", type=int, default=1)
    ap.add_argument("--first-repeat", type=int, default=1)
    ap.add_argument("--kind", help="only questions whose gold route is this (e.g. prediction)")
    ap.add_argument("--ids", help="comma-separated question ids")
    ap.add_argument("--questions", default="eval/questions.csv", help="question file")
    ap.add_argument("--runs", default="results/runs.csv", help="where to record runs")
    ap.add_argument("--data", default=str(DATA.relative_to(ROOT)), help="the data file the agent gets")
    ap.add_argument("--tag", default="", help="prefix for the run folders, e.g. divvy")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    global RUNS
    RUNS = ROOT / a.runs
    qs = list(csv.DictReader(open(ROOT / a.questions)))
    if a.kind:
        qs = [q for q in qs if q["gold_route"] == a.kind]
    if a.ids:
        want = set(a.ids.split(","))
        qs = [q for q in qs if q["id"] in want]
    keys = done()
    spent = door_spent()
    todo = [(q, r) for r in range(a.first_repeat, a.first_repeat + a.repeats) for q in qs
            if (q["id"], a.arm, str(r), str(a.route_only)) not in keys]
    n_pred = sum(q["gold_route"] in ("prediction", "ambiguous") for q, _ in todo)
    est = 0 if a.route_only or a.arm != "A" else n_pred * PER_PREDICTION
    print(f"{len(todo)} runs to do; TabPFN tokens spent so far {spent:,}; estimate for these {est:,}; "
          f"cap {CAP:,}")
    if a.dry_run:
        for q, r in todo:
            print(f"  {q['id']} r{r} {q['question']}")
        return
    if spent + est > CAP:
        print("warning: the estimate goes over the cap; runs stop when the cap is reached")
    sha = commit()
    RUNS.parent.mkdir(parents=True, exist_ok=True)
    new = not RUNS.exists()
    with open(RUNS, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        for q, r in todo:
            if spent + (0 if a.route_only or a.arm != "A" else PER_PREDICTION) > CAP:
                print("stopping: the next run could pass the token cap")
                break
            tag = ("route" if a.route_only else a.arm)
            tag = f"{a.tag}-{tag}" if a.tag else tag
            out = ROOT / "results" / "runs" / tag / f"{q['id']}-r{r}"
            rec, ans = ask(ROOT / a.data, q["question"], arm=a.arm, route_only=a.route_only, out=out)
            if rec["exit_code"] != 0:
                print(f"stopping: {q['id']} r{r} failed (exit {rec['exit_code']}); not recorded, "
                      f"see {out}/transcript.jsonl")
                break
            acceptable = q["acceptable_routes"].split("|")
            row = {
                "id": q["id"], "kind": q["gold_route"], "arm": a.arm, "repeat": r,
                "route_only": a.route_only, "route": rec["route"], "answered_as": rec["answered_as"],
                "gold_route": q["gold_route"], "acceptable": q["acceptable_routes"],
                "route_ok": rec["route"] in acceptable, "seconds": rec["seconds"], "turns": rec["turns"],
                "claude_cost_usd": rec["claude_cost_usd"], "tabpfn_tokens": rec["tabpfn_tokens"],
                "model": rec["model"], "commit": sha, "outside_access": ";".join(rec["outside_access"]),
                "exit_code": rec["exit_code"], "out": str(out.relative_to(ROOT)),
            }
            w.writerow(row)
            f.flush()
            spent = door_spent()
            print(f"{q['id']} r{r} {a.arm}: {rec['route']} ({'ok' if row['route_ok'] else 'WRONG'}) "
                  f"{rec['seconds']}s tokens={rec['tabpfn_tokens']} total={spent:,}", flush=True)


if __name__ == "__main__":
    main()
