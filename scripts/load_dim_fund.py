import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("data/raw/fund_master.csv")

engine = create_engine(
    "sqlite:///bluestock_mf.db"
)

df.to_sql(
    "dim_fund",
    engine,
    if_exists="replace",
    index=False
)

print("dim_fund loaded successfully")
print(df.shape)