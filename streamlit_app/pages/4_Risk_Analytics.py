import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

 
# Page Configuration
 

st.set_page_config(
    page_title="Risk Analytics",
    page_icon="⚠️",
    layout="wide"
)

st.title("⚠️ Mutual Fund Risk Analytics")

 
# Paths

BASE_DIR = Path(__file__).resolve().parents[2]

PROCESSED = BASE_DIR / "data" / "processed"

# Load Data

risk = pd.read_csv(PROCESSED / "risk_metrics.csv")
performance = pd.read_csv(PROCESSED / "scheme_performance.csv")

# Only merge CAGR (avoid duplicate scheme_name/fund_house)

risk = risk.merge(
    performance[
        [
            "scheme_code",
            "cagr_pct"
        ]
    ],
    on="scheme_code",
    how="left"
)

# Plotly bubble size must be positive
risk["var_size"] = risk["var_95_pct"].abs()

# KPI Cards

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Average VaR",
    f"{risk['var_95_pct'].mean():.2f}%"
)

c2.metric(
    "Average CVaR",
    f"{risk['cvar_95_pct'].mean():.2f}%"
)

c3.metric(
    "Average Volatility",
    f"{risk['annual_volatility_pct'].mean():.2f}%"
)

c4.metric(
    "Funds Analysed",
    len(risk)
)

st.divider()

# Highest Risk Funds

st.subheader("📈 Top 10 Highest Volatility Funds")

top_risk = risk.sort_values(
    "annual_volatility_pct",
    ascending=False
).head(10)

fig = px.bar(
    top_risk.sort_values("annual_volatility_pct"),
    x="annual_volatility_pct",
    y="scheme_name",
    orientation="h",
    color="annual_volatility_pct",
    text="annual_volatility_pct",
    labels={
        "annual_volatility_pct": "Annual Volatility (%)",
        "scheme_name": "Fund"
    }
)

fig.update_layout(
    template="plotly_white",
    height=600,
    title="Highest Risk Mutual Funds"
)

st.plotly_chart(
    fig,
    width="stretch"
)

# Risk vs Return

st.subheader("Risk vs Return")

fig = px.scatter(
    risk,
    x="annual_volatility_pct",
    y="cagr_pct",
    size="var_size",
    color="annual_volatility_pct",
    hover_name="scheme_name",
    hover_data=[
        "fund_house",
        "var_95_pct",
        "cvar_95_pct",
        "worst_daily_return_pct"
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

# VaR Distribution

st.subheader("Value at Risk Distribution")

fig = px.histogram(
    risk,
    x="var_95_pct",
    nbins=20,
    color_discrete_sequence=["indianred"]
)

fig.update_layout(
    template="plotly_white",
    height=500,
    xaxis_title="VaR 95 (%)",
    yaxis_title="Funds"
)

st.plotly_chart(
    fig,
    width="stretch"
)

# CVaR Distribution

st.subheader("Conditional Value at Risk")

fig = px.histogram(
    risk,
    x="cvar_95_pct",
    nbins=20,
    color_discrete_sequence=["darkorange"]
)

fig.update_layout(
    template="plotly_white",
    height=500,
    xaxis_title="CVaR 95 (%)",
    yaxis_title="Funds"
)

st.plotly_chart(
    fig,
    width="stretch"
)

# Risk Metrics Table

st.subheader("Risk Metrics")

table = risk[
    [
        "scheme_name",
        "fund_house",
        "annual_volatility_pct",
        "var_95_pct",
        "cvar_95_pct",
        "downside_deviation_pct",
        "worst_daily_return_pct",
        "best_daily_return_pct",
        "cagr_pct"
    ]
].copy()

table.columns = [
    "Scheme",
    "Fund House",
    "Annual Volatility (%)",
    "VaR 95 (%)",
    "CVaR 95 (%)",
    "Downside Deviation (%)",
    "Worst Daily Return (%)",
    "Best Daily Return (%)",
    "CAGR (%)"
]

st.dataframe(
    table,
    width="stretch",
    hide_index=True
)

# Download CSV

csv = table.to_csv(index=False)

st.download_button(
    "⬇ Download Risk Report",
    csv,
    file_name="risk_metrics.csv",
    mime="text/csv"
)