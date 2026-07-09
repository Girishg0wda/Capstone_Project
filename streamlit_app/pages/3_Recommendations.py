import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

 
# Page Config
 

st.set_page_config(
    page_title="Recommendation Engine",
    page_icon="🤖",
    layout="wide"
)

st.title("Mutual Fund Recommendation Engine")

 
# Paths
 

BASE_DIR = Path(__file__).resolve().parents[2]
PROCESSED = BASE_DIR / "data" / "processed"


# Load Data


recommend = pd.read_csv(PROCESSED / "fund_recommendations.csv")


# Sidebar Filters


st.sidebar.header("Investment Preferences")

risk = st.sidebar.radio(
    "Risk Appetite",
    [
        "Conservative",
        "Moderate",
        "Aggressive"
    ]
)


# Recommendation Logic


if risk == "Conservative":

    display = recommend.sort_values(
        by=["volatility_pct", "max_drawdown_pct"],
        ascending=[True, False]
    ).head(10)

elif risk == "Moderate":

    display = recommend.sort_values(
        by="recommendation_score",
        ascending=False
    ).head(10)

else:

    display = recommend.sort_values(
        by=["cagr_pct", "sharpe_ratio"],
        ascending=False
    ).head(10)


# KPI Cards


c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Risk Profile",
    risk
)

c2.metric(
    "Funds Recommended",
    len(display)
)

c3.metric(
    "Average CAGR",
    f"{display['cagr_pct'].mean():.2f}%"
)

c4.metric(
    "Average Sharpe",
    f"{display['sharpe_ratio'].mean():.2f}"
)

st.divider()


# Recommendation Score Chart
 
st.subheader("Top Recommended Funds")

fig = px.bar(
    display.sort_values(
        "recommendation_score"
    ),
    x="recommendation_score",
    y="scheme_name",
    orientation="h",
    color="recommendation_score",
    text="recommendation_score",
    labels={
        "recommendation_score": "Recommendation Score",
        "scheme_name": "Fund"
    }
)

fig.update_layout(
    template="plotly_white",
    height=600,
    title="Top Recommended Mutual Funds"
)

st.plotly_chart(
    fig,
    width="stretch"
)

 
# Risk vs Return Scatter
 

st.subheader("Risk vs Return")

fig = px.scatter(
    display,
    x="volatility_pct",
    y="cagr_pct",
    color="category",
    size="recommendation_score",
    hover_name="scheme_name",
    hover_data=[
        "fund_house",
        "sharpe_ratio",
        "sortino_ratio",
        "latest_nav"
    ]
)

fig.update_layout(
    template="plotly_white",
    height=650,
    xaxis_title="Annual Volatility (%)",
    yaxis_title="CAGR (%)"
)

st.plotly_chart(
    fig,
    width="stretch"
)

# Recommendation Table


st.subheader("Recommendation Details")

table = display[
    [
        "rank",
        "scheme_name",
        "fund_house",
        "category",
        "recommendation_score",
        "cagr_pct",
        "volatility_pct",
        "sharpe_ratio",
        "sortino_ratio",
        "max_drawdown_pct",
        "latest_nav"
    ]
].copy()

table.columns = [
    "Rank",
    "Scheme",
    "Fund House",
    "Category",
    "Recommendation Score",
    "CAGR (%)",
    "Volatility (%)",
    "Sharpe Ratio",
    "Sortino Ratio",
    "Max Drawdown (%)",
    "Latest NAV"
]

st.dataframe(
    table,
    width="stretch",
    hide_index=True
)


# Download Button

csv = table.to_csv(index=False)

st.download_button(
    label="⬇ Download Recommendations",
    data=csv,
    file_name="recommended_funds.csv",
    mime="text/csv"
)