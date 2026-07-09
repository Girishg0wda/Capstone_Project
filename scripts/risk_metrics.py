from pathlib import Path
import pandas as pd
import numpy as np

# Paths

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

INPUT = RAW_DIR / "nav_history.csv"
OUTPUT = PROCESSED_DIR / "risk_metrics.csv"

CONFIDENCE = 0.95

# Risk Functions

def historical_var(returns, confidence=0.95):
    """
    Historical Value at Risk (VaR)
    """
    return np.percentile(
        returns,
        (1 - confidence) * 100
    )


def conditional_var(returns, confidence=0.95):
    """
    Conditional Value at Risk (CVaR)
    """
    var = historical_var(
        returns,
        confidence
    )

    tail = returns[returns <= var]

    if len(tail) == 0:
        return np.nan

    return tail.mean()


def downside_deviation(returns):
    """
    Downside Deviation
    """

    downside = returns[returns < 0]

    if len(downside) == 0:
        return 0

    return downside.std() * np.sqrt(252)


def annual_volatility(returns):
    """
    Annualized Volatility
    """
    return returns.std() * np.sqrt(252)

def main():

    print("=" * 70)
    print("COMPUTING RISK METRICS")
    print("=" * 70)

    df = pd.read_csv(INPUT)

    df["date"] = pd.to_datetime(df["date"])
    df["nav"] = pd.to_numeric(df["nav"])

    df = df.sort_values(
        [
            "scheme_code",
            "date"
        ]
    )

    records = []

    for scheme_code, g in df.groupby("scheme_code"):

        g = g.copy()

        g["daily_return"] = (
            g["nav"]
            .pct_change()
            .replace(
                [np.inf, -np.inf],
                np.nan
            )
        )

        returns = (
            g["daily_return"]
            .dropna()
        )

        if len(returns) < 30:
            continue

        records.append({

            "scheme_code": scheme_code,

            "scheme_name":
                g["scheme_name"].iloc[0],

            "fund_house":
                g["fund_house"].iloc[0],

            "trading_days":
                len(returns),

            "annual_volatility_pct":
                round(
                    annual_volatility(returns) * 100,
                    2
                ),

            "var_95_pct":
                round(
                    historical_var(returns) * 100,
                    2
                ),

            "cvar_95_pct":
                round(
                    conditional_var(returns) * 100,
                    2
                ),

            "downside_deviation_pct":
                round(
                    downside_deviation(returns) * 100,
                    2
                ),

            "worst_daily_return_pct":
                round(
                    returns.min() * 100,
                    2
                ),

            "best_daily_return_pct":
                round(
                    returns.max() * 100,
                    2
                )

        })

    risk = pd.DataFrame(records)

    risk = risk.sort_values(
        "var_95_pct",
        ascending=False
    )

    risk.to_csv(
        OUTPUT,
        index=False
    )

    print()
    print("=" * 70)
    print("RISK METRICS GENERATED")
    print("=" * 70)

    print(f"Funds Processed : {len(risk)}")
    print(f"Saved To        : {OUTPUT}")

    print()
    print(risk.head(10))


if __name__ == "__main__":
    main()