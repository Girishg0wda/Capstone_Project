from pathlib import Path
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# Paths

BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_DIR = BASE_DIR / "data" / "processed"

PERFORMANCE_FILE = PROCESSED_DIR / "scheme_performance.csv"
MASTER_FILE = PROCESSED_DIR / "fund_master_final.csv"

OUTPUT_FILE = PROCESSED_DIR / "fund_recommendations.csv"

# Configuration

WEIGHTS = {
    "cagr": 0.40,
    "sharpe": 0.30,
    "volatility": 0.20,
    "drawdown": 0.10
}

# Load Data

performance = pd.read_csv(PERFORMANCE_FILE)

fund_master = pd.read_csv(MASTER_FILE)[
    [
        "scheme_code",
        "category"
    ]
]

df = performance.merge(
    fund_master,
    on="scheme_code",
    how="left"
)

# Normalization

scaler = MinMaxScaler()

# Higher is better
df["cagr_score"] = scaler.fit_transform(
    df[["cagr_pct"]]
)

df["sharpe_score"] = scaler.fit_transform(
    df[["sharpe_ratio"]]
)

# Lower is better
df["volatility_score"] = 1 - scaler.fit_transform(
    df[["volatility_pct"]]
)

# Max drawdown is negative.
# Smaller drawdown (closer to zero) should receive a higher score.
df["drawdown_score"] = scaler.fit_transform(
    df[["max_drawdown_pct"]]
)

df = df[df["trading_days"] >= 252].copy()

# Final Recommendation Score 

df["recommendation_score"] = (

    WEIGHTS["cagr"] * df["cagr_score"]

    +

    WEIGHTS["sharpe"] * df["sharpe_score"]

    +

    WEIGHTS["volatility"] * df["volatility_score"]

    +

    WEIGHTS["drawdown"] * df["drawdown_score"]

)

df["recommendation_score"] = (
    df["recommendation_score"] * 100
).round(2)

# Ranking

df = df.sort_values(
    "recommendation_score",
    ascending=False
).reset_index(drop=True)

df["rank"] = df.index + 1

# Final Columns

recommendations = df[
    [
        "rank",
        "scheme_code",
        "scheme_name",
        "fund_house",
        "category",
        "recommendation_score",
        "cagr_pct",
        "annual_volatility_pct",
        "sharpe_ratio",
        "sortino_ratio",
        "max_drawdown_pct",
        "latest_nav"
    ]
]

recommendations.to_csv(
    OUTPUT_FILE,
    index=False
)

# Summary

print("=" * 70)
print("MUTUAL FUND RECOMMENDATIONS GENERATED")
print("=" * 70)

print(f"Funds Ranked : {len(recommendations)}")
print(f"Saved To     : {OUTPUT_FILE}")

print()

print(
    recommendations.head(10)
)