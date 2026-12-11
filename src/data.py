"""Download and clean UCI Online Retail II, then write the agent's view of it.

Online Retail II (UCI id 502, CC BY 4.0): every invoice line of a UK online
gift retailer from 1 Dec 2009 to 9 Dec 2011.

    python src/data.py

Writes
    data/retail.parquet               all cleaned sales lines (used for gold answers)
    data/retail_to_2011-11-24.csv     sales up to the cutoff: the only file the agent sees in the eval
    data/retail_to_2011-11-10.csv     an earlier cut for developing the skill and tools; its
                                      prediction window (11 to 24 Nov 2011) is inside the eval cut
"""

import io
import zipfile
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
URL = "https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip"
ZIP = DATA / "raw" / "online_retail_ii.zip"
CUTOFF = pd.Timestamp("2011-11-25")  # the agent sees everything before this
HORIZON_END = pd.Timestamp("2011-12-09")  # questions ask about 25 Nov to 8 Dec 2011
AGENT_CSV = DATA / "retail_to_2011-11-24.csv"
DEV_CUTOFF = pd.Timestamp("2011-11-11")
DEV_CSV = DATA / "retail_to_2011-11-10.csv"

# Postage, fees, manual adjustments and vouchers are not products.
NON_PRODUCT = {"POST", "DOT", "M", "C2", "D", "S", "B", "BANK CHARGES", "AMAZONFEE",
               "PADS", "ADJUST", "ADJUST2", "TEST001", "TEST002", "CRUK"}


def download():
    if ZIP.exists():
        return
    ZIP.parent.mkdir(parents=True, exist_ok=True)
    r = requests.get(URL, timeout=600)
    r.raise_for_status()
    ZIP.write_bytes(r.content)


def load():
    with zipfile.ZipFile(ZIP) as z:
        raw = z.read("online_retail_II.xlsx")
    sheets = pd.read_excel(io.BytesIO(raw), sheet_name=None, dtype={"Invoice": str, "StockCode": str})
    return pd.concat(sheets.values(), ignore_index=True)


def clean(df):
    df = df.rename(columns={"Customer ID": "CustomerID"})
    n0 = len(df)
    df["StockCode"] = df["StockCode"].str.strip().str.upper()
    df = df[~df["Invoice"].str.startswith("C")]           # cancellations
    df = df[(df["Quantity"] > 0) & (df["Price"] > 0)]
    df = df[~df["StockCode"].isin(NON_PRODUCT)]
    df = df[~df["StockCode"].str.startswith("GIFT")]
    df = df.drop_duplicates()
    # One description per product: its most common one before the cutoff.
    desc = (df[df["InvoiceDate"] < CUTOFF].dropna(subset=["Description"])
              .groupby("StockCode")["Description"]
              .agg(lambda s: s.str.strip().value_counts().index[0]))
    df["Description"] = df["StockCode"].map(desc).fillna(df["Description"].str.strip())
    df["CustomerID"] = df["CustomerID"].astype("Int64")
    df = df.sort_values(["InvoiceDate", "Invoice"]).reset_index(drop=True)
    print(f"{n0:,} raw lines -> {len(df):,} sales lines")
    return df[["Invoice", "StockCode", "Description", "Quantity", "InvoiceDate",
               "Price", "CustomerID", "Country"]]


def main():
    download()
    df = clean(load())
    DATA.mkdir(exist_ok=True)
    df.to_parquet(DATA / "retail.parquet", index=False)
    for cutoff, path in ((CUTOFF, AGENT_CSV), (DEV_CUTOFF, DEV_CSV)):
        cut = df[df["InvoiceDate"] < cutoff]
        cut.to_csv(path, index=False)
        print(f"{path.name}: {len(cut):,} lines, {cut['InvoiceDate'].min()} to {cut['InvoiceDate'].max()}")


if __name__ == "__main__":
    main()
