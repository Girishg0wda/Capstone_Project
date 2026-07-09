import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(layout="wide")

st.title("Executive Dashboard")

# Paths

BASE_DIR = Path(__file__).resolve().parents[2]

RAW = BASE_DIR / "data" / "raw"
PROCESSED = BASE_DIR / "data" / "processed"

# Load Data

fund = pd.read_csv(PROCESSED / "fund_master_final.csv")
nav = pd.read_csv(RAW / "nav_history.csv")
perf = pd.read_csv(PROCESSED / "scheme_performance.csv")
txn = pd.read_csv(RAW / "investor_transactions.csv")

nav["date"] = pd.to_datetime(nav["date"])


# KPIs

c1, c2, c3, c4 = st.columns(4)

c1.metric("Funds", len(fund))
c2.metric("NAV Records", f"{len(nav):,}")
c3.metric("Transactions", f"{len(txn):,}")
c4.metric("Average CAGR", f"{perf['cagr_pct'].mean():.2f}%")

st.divider()

# Category Filter

category = st.sidebar.multiselect(
    "Category",
    sorted(fund["category"].unique()),
    default=sorted(fund["category"].unique())
)

fund_filtered = fund[
    fund["category"].isin(category)
]

perf = perf.merge(
    fund_filtered[
        ["scheme_code","category"]
    ],
    on="scheme_code"
)

nav = nav[
    nav["scheme_code"].isin(
        fund_filtered["scheme_code"]
    )
].copy()

# Top Recommended (using CAGR)

top = perf.sort_values(
    "cagr_pct",
    ascending=False
).head(10)

fig = px.bar(
    top,
    x="cagr_pct",
    y="scheme_name",
    orientation="h",
    color="cagr_pct",
    title="Top 10 Funds by CAGR"
)

fig.update_layout(height=500)

st.plotly_chart(
    fig,
    use_container_width=True
)


# Category Distribution


fig = px.pie(
    fund_filtered,
    names="category",
    title="Fund Categories"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# NAV Trend


sample = (
    nav["scheme_name"]
    .drop_duplicates()
    .head(5)
)

fig = px.line(
    nav[
        nav["scheme_name"].isin(sample)
    ],
    x="date",
    y="nav",
    color="scheme_name",
    title="NAV Trend"
)

fig.update_layout(
    height=500,
    margin=dict(t=40, b=40, l=20, r=20)
)

st.plotly_chart(fig, width="stretch")