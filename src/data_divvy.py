"""Download Chicago bike share trips (Divvy) and write the agent's view of them.

Divvy trip data, Jan 2023 to Nov 2024, from the operator's public monthly
files, used under the Divvy Data License Agreement
(https://divvybikes.com/data-license-agreement), which does not allow
redistributing the data as a dataset: it is downloaded here, never committed.

    python src/data_divvy.py

Writes
    data/divvy.parquet                 all trips (used for gold answers)
    data/divvy_to_2024-10-20.csv       trips up to the cutoff: the only file the agent sees
    data/divvy_to_2024-09-22.csv       an earlier cut for the pilot only
"""

import io
import zipfile
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RAW = DATA / "raw" / "divvy"
URL = "https://divvy-tripdata.s3.amazonaws.com/{ym}-divvy-tripdata.zip"
MONTHS = [f"{y}{m:02d}" for y in (2023, 2024) for m in range(1, 13)][:23]  # Jan 2023 to Nov 2024
CUTOFF = pd.Timestamp("2024-10-21")      # the agent sees everything before this
DEV_CUTOFF = pd.Timestamp("2024-09-23")
AGENT_CSV = DATA / "divvy_to_2024-10-20.csv"
DEV_CSV = DATA / "divvy_to_2024-09-22.csv"
COLS = ["started_at", "ended_at", "start_station_name", "start_station_id",
        "end_station_name", "rideable_type", "member_casual"]


def download(ym):
    f = RAW / f"{ym}-divvy-tripdata.zip"
    if not f.exists():
        RAW.mkdir(parents=True, exist_ok=True)
        r = requests.get(URL.format(ym=ym), timeout=600)
        r.raise_for_status()
        f.write_bytes(r.content)
    with zipfile.ZipFile(f) as z:
        name = next(n for n in z.namelist() if n.endswith(".csv") and not n.startswith("__MACOSX"))
        return pd.read_csv(io.BytesIO(z.read(name)), usecols=COLS + ["ride_id"],
                           dtype={"start_station_id": str})


def main():
    df = pd.concat([download(ym) for ym in MONTHS], ignore_index=True)
    n0 = len(df)
    df = df.drop_duplicates("ride_id").drop(columns="ride_id")
    for c in ("started_at", "ended_at"):
        df[c] = pd.to_datetime(df[c], format="mixed").dt.floor("s")
    for c in ("start_station_name", "end_station_name", "start_station_id"):
        df[c] = df[c].str.strip()
    df = df.sort_values("started_at").reset_index(drop=True)[COLS]
    print(f"{n0:,} rows -> {len(df):,} trips, {df.started_at.min()} to {df.started_at.max()}")
    df.to_parquet(DATA / "divvy.parquet", index=False)
    for cutoff, path in ((CUTOFF, AGENT_CSV), (DEV_CUTOFF, DEV_CSV)):
        cut = df[df["started_at"] < cutoff]
        cut.to_csv(path, index=False)
        print(f"{path.name}: {len(cut):,} trips, {cut['started_at'].min()} to {cut['started_at'].max()}")


if __name__ == "__main__":
    main()
