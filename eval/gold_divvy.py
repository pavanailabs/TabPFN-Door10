"""Gold answers for eval/questions_divvy.csv, from all trips (data/divvy.parquet).

    python eval/gold_divvy.py

"Today" is Mon 21 Oct 2024, the day after the agent's data ends. A ride is a
trip row and belongs to the station it started at, by station name. Next week
is 21 to 27 Oct 2024, the next two weeks 21 Oct to 3 Nov, last week 14 to 20
Oct. Station questions cover the 1,755 stations with a ride start in the 365
days before today; a station with no rides in the window counts as zero.

Writes eval/gold_divvy.json and eval/gold/D*.csv.
"""
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "eval"
TODAY = pd.Timestamp("2024-10-21")
DAY = pd.Timedelta(days=1)
W7 = (TODAY, TODAY + 7 * DAY)
W14 = (TODAY, TODAY + 14 * DAY)
LY14 = (W14[0] - 364 * DAY, W14[1] - 364 * DAY)   # same weekdays a year earlier
ST = "start_station_name"


def between(d, a, b):
    return d[(d.started_at >= pd.Timestamp(a)) & (d.started_at < pd.Timestamp(b))]


def main():
    d = pd.read_parquet(ROOT / "data" / "divvy.parquet")
    past = d[d.started_at < TODAY]
    g = {}

    def num(i, v, tol=0.01, alt=None, note=""):
        g[i] = {"type": "number", "value": round(float(v), 4), "tol": tol,
                "alt": [round(float(a), 4) for a in alt or []], "note": note}

    def ids(i, v, note=""):
        g[i] = {"type": "ids", "value": [str(x) for x in v], "note": note}

    streeter = "Streeter Dr & Grand Ave"
    num("D01", len(between(past[past[ST] == streeter], "2024-09-01", "2024-10-01")))
    y24 = between(past, "2024-01-01", TODAY)
    num("D02", (y24.member_casual == "member").mean())
    ids("D03", between(past, TODAY - 7 * DAY, TODAY).groupby(ST).size().nlargest(1).index)
    aug = between(past, "2024-08-01", "2024-09-01")
    num("D04", (aug.rideable_type == "electric_bike").sum(),
        alt=[aug.rideable_type.isin(["electric_bike", "electric_scooter"]).sum()],
        note="electric_bike only; electric bikes plus scooters also counts")
    jul = between(past, "2024-07-01", "2024-08-01")
    num("D05", ((jul.ended_at - jul.started_at).dt.total_seconds() / 60).median(), tol=0.02)
    ids("D06", between(past, "2023-01-01", "2024-01-01").groupby(ST).size().nlargest(5).index)
    num("D26", len(between(past[past[ST] == streeter], TODAY - DAY, TODAY)), note="yesterday = Sun 20 Oct 2024")

    fut7, fut14 = between(d, *W7), between(d, *W14)
    num("D07", len(fut7), tol=0)
    num("D08", len(fut14), tol=0)
    num("D09", (fut14.member_casual == "member").sum(), tol=0)
    num("D10", (fut7[ST] == streeter).sum(), tol=0)
    num("D11", (fut14[ST] == "Kingsbury St & Kinzie St").sum(), tol=0)
    last_week = len(between(past, TODAY - 7 * DAY, TODAY))
    g["D18"] = {"type": "bool", "value": bool(len(fut7) > last_week), "note": f"{len(fut7)} vs {last_week}"}
    oct_known = len(between(past, "2024-10-01", TODAY))
    num("D27", len(between(d, "2024-10-01", "2024-11-01")), tol=0,
        note=f"1-20 Oct is in the data ({oct_known}); 21-31 Oct is predicted")

    stations = pd.Index(between(past, TODAY - 365 * DAY, TODAY)[ST].dropna().unique())
    (OUT / "gold").mkdir(exist_ok=True)

    def truth(i, s, kind, extra):
        s.reindex(stations).fillna(0).rename("actual").rename_axis(ST).reset_index().to_csv(
            OUT / "gold" / f"{i}.csv", index=False)
        g[i] = {"type": kind, "entity": ST, "n": len(stations), **extra}

    n7 = fut7.groupby(ST).size().reindex(stations).fillna(0)
    n14 = fut14.groupby(ST).size().reindex(stations).fillna(0)
    ly = between(d, *LY14).groupby(ST).size().reindex(stations).fillna(0)
    truth("D12", n14, "topk", {"k": 10, "measure": "ride starts"})
    truth("D13", fut14[fut14.member_casual == "casual"].groupby(ST).size(), "topk",
          {"k": 10, "measure": "casual ride starts"})
    truth("D14", (n7 >= 100).astype(int), "auc", {"positive": "at least 100 ride starts"})
    truth("D15", (n14 > ly).astype(int), "auc", {"positive": "more ride starts than last year"})
    truth("D16", (n7 == 0).astype(int), "auc", {"positive": "does not get any ride starts"})
    c7 = fut7.groupby([ST, "member_casual"]).size().unstack(fill_value=0).reindex(stations).fillna(0)
    truth("D17", (c7.get("casual", 0) > c7.get("member", 0)).astype(int), "auc",
          {"positive": "more casual than member ride starts"})

    json.dump(g, open(OUT / "gold_divvy.json", "w"), indent=1)
    for i in sorted(g):
        print(i, {k: v for k, v in g[i].items() if k != "type"})
    for i in ("D14", "D15", "D16", "D17"):
        t = pd.read_csv(OUT / "gold" / f"{i}.csv")
        print(i, "positives", int(t.actual.sum()), "of", len(t))


if __name__ == "__main__":
    main()
