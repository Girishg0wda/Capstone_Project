import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine

raw_path = Path("data/raw")

nav_files = [
    "hdfc_top100_nav.csv",
    "sbi_bluechip.csv",
    "icici_bluechip.csv",
    "nippon_largecap.csv",
    "axis_bluechip.csv",
    "kotak_bluechip.csv"
]

all_nav = []

for file in nav_files:

    df = pd.read_csv(raw_path / file)

    if "amfi_code" not in df.columns:

        if "hdfc" in file:
            df["amfi_code"] = 125497

    all_nav.append(df)

nav_df = pd.concat(
    all_nav,
    ignore_index=True
)

nav_df["date"] = pd.to_datetime(
    nav_df["date"],
    dayfirst=True
)

nav_df["nav"] = pd.to_numeric(
    nav_df["nav"]
)

engine = create_engine(
    "sqlite:///bluestock_mf.db"
)

nav_df.to_sql(
    "fact_nav",
    engine,
    if_exists="replace",
    index=False
)

print(nav_df.head())
print()
print("Rows:", len(nav_df))
