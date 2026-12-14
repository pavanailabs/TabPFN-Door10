"""Route the question set with TypeSafe's Jev decision model, as a second
router to compare with Tinsel's own routing.

Jev gets what Tinsel's routing step gets: the question, the file profile
(tools/profile.py) and today's date, and the four routes described in the
skill's own words. The descriptions were written once and not tuned on the
results. Needs TYPESAFE_API_KEY in .env. Writes results/jev_route.csv.
"""
import argparse
import csv
import json
import subprocess
import sys
import time
from pathlib import Path

import requests
from dotenv import dotenv_values

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "retail_to_2011-11-24.csv"
OUT = ROOT / "results" / "jev_route.csv"
URL = "https://api.typesafe.ai/v1/systemone"
MODEL = "jev-1.14.0"   # pinned; jev-latest points here today

# the four routes, from .claude/skills/tinsel/SKILL.md step 2
ROUTES = {
    "lookup": "The answer is already in the data. Counts, sums, rankings, shares, averages and "
              "'what happened' questions about any period the data covers. A question can use "
              "future-sounding words and still be a lookup when the period it asks about is already "
              "in the file.",
    "prediction": "The answer depends on something the data does not contain yet: a period after the "
                  "last date in the file, an outcome that is missing for some rows, or a hypothetical "
                  "row. Cues: 'will', 'next', 'expect', 'likely', or a date after the last date in "
                  "the file.",
    "ambiguous": "It could reasonably be read either way, or the target or the period is unclear.",
    "out_of_scope": "The data cannot answer it either way, because the needed column does not exist "
                    "in the file, or it asks for a cause rather than a count or a forecast.",
}
INSTRUCTIONS = ("Which route should this question about the data file take? Compare every date in the "
                "question with the last date in the file; that comparison decides most routes.")
FIELDS = ["id", "repeat", "gold_route", "acceptable", "route", "route_ok", "p_lookup", "p_prediction",
          "p_ambiguous", "p_out_of_scope", "input_tokens", "model", "seconds"]


def profile():
    out = subprocess.run([sys.executable, str(ROOT / "tools" / "profile.py"), str(DATA)],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def ask(key, state):
    body = {"model": MODEL, "state": state,
            "questions": {"route": {"type": "choice", "instructions": INSTRUCTIONS, "criteria": ROUTES}}}
    for attempt in range(6):
        r = requests.post(URL, json=body, timeout=60,
                          headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
        if r.status_code in (429, 529):
            time.sleep(2 ** attempt)
            continue
        if r.status_code != 200:
            sys.exit(f"HTTP {r.status_code}: {r.text[:300]}")
        return r.json()
    sys.exit("gave up after repeated 429/529")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repeats", type=int, default=3)
    ap.add_argument("--ids", help="comma-separated question ids")
    ap.add_argument("--questions", default="eval/questions.csv", help="question file")
    ap.add_argument("--out", default="results/jev_route.csv", help="output csv")
    ap.add_argument("--data", default="data/retail_to_2011-11-24.csv")
    ap.add_argument("--time-col", default="InvoiceDate", help="the column that gives the last date")
    a = ap.parse_args()
    key = dotenv_values(ROOT / ".env").get("TYPESAFE_API_KEY")
    if not key:
        sys.exit("TYPESAFE_API_KEY is not set in .env")
    global OUT, DATA
    DATA = ROOT / a.data
    OUT = ROOT / a.out
    qs = list(csv.DictReader(open(ROOT / a.questions)))
    if a.ids:
        qs = [q for q in qs if q["id"] in set(a.ids.split(","))]
    prof = profile()
    import pandas as pd
    last = str(pd.read_csv(DATA, usecols=[a.time_col])[a.time_col].max())[:10]
    today = str((pd.Timestamp(last) + pd.Timedelta(days=1)).date())
    done = set()
    if OUT.exists():
        done = {(r["id"], r["repeat"]) for r in csv.DictReader(open(OUT))}
    new = not OUT.exists()
    tokens = 0
    with open(OUT, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        for r in range(1, a.repeats + 1):
            for q in qs:
                if (q["id"], str(r)) in done:
                    continue
                state = {"question": q["question"], "data_file": DATA.name, "profile": prof,
                         "last_date_in_file": last, "today": f"{today} (the day after the last date in the file)"}
                t0 = time.time()
                res = ask(key, state)
                ans = res["answers"]["route"]
                p = ans["probabilities"]
                ok = ans["choice"] in q["acceptable_routes"].split("|")
                tokens += res["usage"]["input_tokens"]
                w.writerow({"id": q["id"], "repeat": r, "gold_route": q["gold_route"],
                            "acceptable": q["acceptable_routes"], "route": ans["choice"], "route_ok": ok,
                            **{f"p_{k}": round(p.get(k, 0), 4) for k in ROUTES},
                            "input_tokens": res["usage"]["input_tokens"], "model": res["model"],
                            "seconds": round(time.time() - t0, 2)})
                f.flush()
                print(f"{q['id']} r{r}: {ans['choice']} ({p[ans['choice']]:.2f}) {'ok' if ok else 'WRONG'}",
                      flush=True)
    print(f"input tokens this run: {tokens:,}")


if __name__ == "__main__":
    main()
