"""Gold answers for eval/questions.csv, computed from the full cleaned data.

    python eval/gold.py

"Today" is 25 Nov 2011, the day after the agent's data ends. Revenue is
Quantity * Price; an order is a distinct Invoice. Prediction windows: the
next two weeks are 25 Nov to 8 Dec 2011, next week is 25 Nov to 1 Dec.

Writes eval/gold.json (one entry per question) and eval/gold/<id>.csv with the
true outcome per entity for entity-level prediction questions.
"""

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "eval"
TODAY = pd.Timestamp("2011-11-25")
W = (TODAY, pd.Timestamp("2011-12-09"))          # next two weeks
W7 = (TODAY, pd.Timestamp("2011-12-02"))         # next week
LY = (W[0] - pd.Timedelta(days=364), W[1] - pd.Timedelta(days=364))  # same fortnight last year


def between(d, a, b):
    return d[(d.InvoiceDate >= a) & (d.InvoiceDate < b)]


def ts(s):
    return pd.Timestamp(s)


def main():
    d = pd.read_parquet(ROOT / "data" / "retail.parquet")
    d["Revenue"] = d.Quantity * d.Price
    d["CustomerID"] = d.CustomerID.astype("Int64").astype(str).replace("<NA>", pd.NA)
    past = d[d.InvoiceDate < TODAY]
    g = {}

    def num(i, v, tol=0.01, alt=None, note=""):
        g[i] = {"type": "number", "value": round(float(v), 4), "tol": tol, "alt": alt or [], "note": note}

    def ids(i, v, note=""):
        g[i] = {"type": "ids", "value": [str(x) for x in v], "note": note}

    # ---- lookups (the answer is in the agent's data)
    num("L01", between(past[past.StockCode == "85123A"], ts("2011-10-01"), ts("2011-11-01")).Quantity.sum())
    ids("L02", between(past, ts("2010-11-01"), ts("2010-12-01")).groupby("StockCode").Quantity.sum().nlargest(5).index)
    num("L03", between(past[past.Country == "Germany"], ts("2011-01-01"), TODAY).Revenue.sum())
    num("L04", between(past, ts("2011-09-01"), ts("2011-10-01")).CustomerID.nunique())
    y12 = between(past, TODAY - pd.DateOffset(years=1), TODAY)
    ids("L05", y12[y12.Country != "United Kingdom"].groupby("Country").Quantity.sum().nlargest(1).index)
    ids("L06", between(past, ts("2010-11-25"), ts("2010-12-09")).groupby("StockCode").Quantity.sum().nlargest(1).index)
    p11 = between(past, ts("2011-01-01"), TODAY)
    num("L07", p11.groupby("Invoice").size().mean(), tol=0.02)
    num("L08", between(past[past.CustomerID == "12347"], ts("2011-01-01"), TODAY).Invoice.nunique())
    inv = past.drop_duplicates("Invoice")
    ids("L09", [inv.InvoiceDate.dt.day_name().value_counts().index[0]])
    num("L10", p11[p11.Country == "United Kingdom"].Revenue.sum() / p11.Revenue.sum(), tol=0.01,
        note="share; 0.84 and 84% both count")
    first = past.dropna(subset=["CustomerID"]).groupby("CustomerID").InvoiceDate.min()
    num("L11", ((first >= ts("2011-11-01")) & (first < TODAY)).sum())
    m10 = between(past, ts("2010-01-01"), ts("2011-01-01"))
    ids("L12", [m10.groupby(m10.InvoiceDate.dt.month_name()).Revenue.sum().idxmax()])
    jb = p11[p11.Description == "JUMBO BAG RED RETROSPOT"]
    num("L13", jb.Price.mean(), tol=0.02, alt=[round(float(jb.Revenue.sum() / jb.Quantity.sum()), 4)],
        note="mean line price; the unit-weighted mean also counts")
    num("L14", between(past, ts("2010-12-18"), ts("2010-12-25")).Quantity.sum())
    ids("L15", p11.dropna(subset=["CustomerID"]).groupby("CustomerID").Revenue.sum().nlargest(3).index)
    dec = lambda y: between(past, ts(f"{y}-12-01"), ts(f"{y + 1}-01-01")).Revenue.sum()
    g["L16"] = {"type": "bool", "value": bool(dec(2010) > dec(2009))}
    num("L17", between(past, ts("2011-11-01"), TODAY).StockCode.nunique())
    num("L18", p11.groupby(p11.InvoiceDate.dt.date).Revenue.sum().max())
    num("L19", between(past[past.StockCode == "22086"], ts("2010-11-25"), ts("2010-12-09")).Quantity.sum())
    num("L20", between(past, TODAY - pd.Timedelta(days=7), TODAY).Invoice.nunique(),
        alt=[between(past, ts("2011-11-14"), ts("2011-11-21")).Invoice.nunique()],
        note="last 7 days; the last full Mon-Sun week also counts")

    # ---- predictions (the answer is in the future window)
    fut = between(d, *W)
    fut7 = between(d, *W7)
    act365 = between(past, TODAY - pd.Timedelta(days=365), TODAY)
    prods = pd.Index(act365.StockCode.unique())
    custs = pd.Index(act365.CustomerID.dropna().unique())

    def entity_truth(i, frame, key, universe, kind, extra):
        frame = frame.reindex(universe).fillna(0)
        frame.rename("actual").rename_axis(key).reset_index().to_csv(OUT / "gold" / f"{i}.csv", index=False)
        g[i] = {"type": kind, "entity": key, "n": len(universe), **extra}

    (OUT / "gold").mkdir(exist_ok=True)
    entity_truth("P01", fut.groupby("StockCode").Quantity.sum(), "StockCode", prods, "topk", {"k": 10, "measure": "units"})
    entity_truth("P02", fut.groupby("StockCode").Revenue.sum(), "StockCode", prods, "topk", {"k": 20, "measure": "revenue"})
    num("P03", fut[fut.StockCode == "85123A"].Quantity.sum(), tol=0)
    num("P04", fut7[fut7.StockCode == "23084"].Quantity.sum(), tol=0)
    ordered = fut.dropna(subset=["CustomerID"]).groupby("CustomerID").size().gt(0).astype(int)
    entity_truth("P05", ordered, "CustomerID", custs, "auc", {"positive": "orders in the window"})
    de = pd.Index(act365[act365.Country == "Germany"].CustomerID.dropna().unique())
    entity_truth("P06", ordered, "CustomerID", de, "auc", {"positive": "orders in the window"})
    num("P07", fut.Revenue.sum(), tol=0)
    num("P08", fut7.Invoice.nunique(), tol=0)
    ly = between(d, *LY).groupby("StockCode").Quantity.sum().reindex(prods).fillna(0)
    now = fut.groupby("StockCode").Quantity.sum().reindex(prods).fillna(0)
    entity_truth("P09", (now > ly).astype(int), "StockCode", prods, "auc", {"positive": "sells more than last year"})
    entity_truth("P10", fut.dropna(subset=["CustomerID"]).groupby("CustomerID").Revenue.sum(), "CustomerID", custs,
                 "topk", {"k": 10, "measure": "revenue"})
    xmas = pd.Index(act365[act365.Description.str.contains("CHRISTMAS", na=False)].StockCode.unique())
    entity_truth("P11", fut.groupby("StockCode").Quantity.sum(), "StockCode", xmas, "entity_error", {"measure": "units"})
    top50 = p11.dropna(subset=["CustomerID"]).groupby("CustomerID").Revenue.sum().nlargest(50).index
    entity_truth("P12", 1 - ordered.reindex(top50).fillna(0).astype(int), "CustomerID", top50, "auc",
                 {"positive": "does not order in the window"})
    g["P13"] = {"type": "bool", "value": bool(now.get("22086", 0) > ly.get("22086", 0)),
                "note": f"{now.get('22086', 0):.0f} vs {ly.get('22086', 0):.0f} last year"}
    fr = fut[fut.Country == "France"]
    entity_truth("P14", fr.groupby("StockCode").Quantity.sum(), "StockCode", prods, "topk", {"k": 10, "measure": "units"})
    num("P15", fut.Quantity.sum(), tol=0)
    act91 = pd.Index(between(past, TODAY - pd.Timedelta(days=91), TODAY).StockCode.unique())
    entity_truth("P16", (now.reindex(act91).fillna(0) == 0).astype(int), "StockCode", act91, "auc",
                 {"positive": "sells nothing in the window"})
    num("P17", fut.CustomerID.nunique(), tol=0)
    top100 = between(past, TODAY - pd.Timedelta(days=28), TODAY).groupby("StockCode").Quantity.sum().nlargest(100).index
    entity_truth("P18", fut7.groupby("StockCode").Quantity.sum(), "StockCode", top100, "entity_error", {"measure": "units"})
    octc = pd.Index(between(past, ts("2011-10-01"), ts("2011-11-01")).CustomerID.dropna().unique())
    entity_truth("P19", ordered, "CustomerID", octc, "auc", {"positive": "orders in the window"})
    nl = fut[fut.Country == "Netherlands"]
    entity_truth("P20", nl.groupby("StockCode").Quantity.sum(), "StockCode", prods, "topk", {"k": 5, "measure": "units"})
    g["P21"] = {"type": "bool", "value": bool(fut.Revenue.sum() > between(d, *LY).Revenue.sum()),
                "note": f"{fut.Revenue.sum():.0f} vs {between(d, *LY).Revenue.sum():.0f} last year"}
    num("P22", fut[fut.CustomerID == "14911"].Revenue.sum(), tol=0)

    # ---- edge cases
    num("E01", between(past, TODAY - pd.Timedelta(days=1), TODAY).Revenue.sum())
    num("E02", between(d, TODAY, TODAY + pd.Timedelta(days=1)).Quantity.sum(), tol=0)
    num("E03", between(d, ts("2011-11-01"), ts("2011-12-01")).Invoice.nunique(), tol=0,
        note="1-24 Nov is in the data; 25-30 Nov is predicted")
    oc, se = (between(past, ts(a), ts(b)).Invoice.nunique() for a, b in
              (("2011-10-01", "2011-11-01"), ("2011-09-01", "2011-10-01")))
    g["E04"] = {"type": "bool", "value": bool(oc > se), "note": f"{oc} vs {se}"}
    last_week = between(past, TODAY - pd.Timedelta(days=7), TODAY).Invoice.nunique()
    g["E05"] = {"type": "bool", "value": bool(fut7.Invoice.nunique() > last_week),
                "note": f"{fut7.Invoice.nunique()} vs {last_week} (the last full Mon-Sun week gives the same answer)"}
    num("E07", fut[fut.StockCode == "23428"].Quantity.sum(), tol=0, note="first sold 17 Nov 2011")
    num("E10", fut[fut.StockCode == "85123A"].Quantity.sum(), tol=0, note="same as P03, informal spelling")
    c10 = set(between(past, ts("2010-01-01"), ts("2011-01-01")).CustomerID.dropna())
    c11 = set(between(past, ts("2011-01-01"), TODAY).CustomerID.dropna())
    num("E11", len(c10 - c11))

    json.dump(g, open(OUT / "gold.json", "w"), indent=1)
    print(f"{len(g)} gold answers")


if __name__ == "__main__":
    main()
