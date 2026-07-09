import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Fund Explorer",
    layout="wide"
)

st.title("🔍 Mutual Fund Explorer")


# Paths


BASE_DIR = Path(__file__).resolve().parents[2]

RAW = BASE_DIR / "data" / "raw"
PROCESSED = BASE_DIR / "data" / "processed"


# Load Data


fund = pd.read_csv(PROCESSED / "fund_master_final.csv")
nav = pd.read_csv(RAW / "nav_history.csv")
perf = pd.read_csv(PROCESSED / "scheme_performance.csv")
rec = pd.read_csv(PROCESSED / "fund_recommendations.csv")

nav["date"] = pd.to_datetime(nav["date"])


# Merge Data


details = perf.merge(
    fund[
        [
            "scheme_code",
            "category"
        ]
    ],
    on="scheme_code",
    how="left"
)

details = details.merge(
    rec[
        [
            "scheme_code",
            "recommendation_score",
            "rank"
        ]
    ],
    on="scheme_code",
    how="left"
)


# Fund Selector


selected = st.selectbox(
    "Select Mutual Fund",
    sorted(details["scheme_name"].unique())
)

row = details[
    details["scheme_name"] == selected
].iloc[0]


# KPI Cards


c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "CAGR",
    f"{row['cagr_pct']:.2f}%"
)

c2.metric(
    "Sharpe",
    f"{row['sharpe_ratio']:.2f}"
)

c3.metric(
    "Volatility",
    f"{row['volatility_pct']:.2f}%"
)

c4.metric(
    "Recommendation Rank",
    int(row["rank"])
)

st.divider()


# Fund Details


left, right = st.columns(2)

with left:

    st.subheader("Fund Information")

    st.write(f"**Scheme Code:** {row['scheme_code']}")
    st.write(f"**Fund House:** {row['fund_house']}")
    st.write(f"**Category:** {row['category']}")
    st.write(f"**Latest NAV:** ₹{row['latest_nav']:.2f}")
    st.write(f"**Trading Days:** {row['trading_days']}")

with right:

    st.subheader("Performance")

    st.write(f"Annual Return : **{row['annual_return_pct']:.2f}%**")
    st.write(f"Sortino Ratio : **{row['sortino_ratio']:.2f}**")
    st.write(f"Max Drawdown : **{row['max_drawdown_pct']:.2f}%**")
    st.write(f"Recommendation Score : **{row['recommendation_score']:.2f}**")

st.divider()


# NAV History


history = nav[
    nav["scheme_code"] == row["scheme_code"]
]

fig = px.line(
    history,
    x="date",
    y="nav",
    title=f"NAV History - {selected}"
)

fig.update_layout(
    height=500,
    template="plotly_white"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# Monthly Returns 

history = history.sort_values("date")

history["daily_return"] = history["nav"].pct_change()

fig = px.histogram(
    history,
    x="daily_return",
    nbins=50,
    title="Distribution of Daily Returns"
)

fig.update_layout(
    template="plotly_white"
)

st.plotly_chart(
    fig,
    use_container_width=True
)