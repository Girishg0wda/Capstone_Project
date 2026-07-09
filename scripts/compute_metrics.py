from pathlib import Path
import pandas as pd
import numpy as np

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

RAW_DIR.mkdir(exist_ok=True)
PROCESSED_DIR.mkdir(exist_ok=True)

INPUT = RAW_DIR / "nav_history.csv"
OUTPUT = PROCESSED_DIR / "scheme_performance.csv"

RISK_FREE_RATE = 0.065


def annual_return(daily_returns):
    return daily_returns.mean() * 252


def annual_volatility(daily_returns):
    return daily_returns.std() * np.sqrt(252)


def cagr(nav_series, date_series):

    start_nav = nav_series.iloc[0]
    end_nav = nav_series.iloc[-1]

    years = (
        date_series.iloc[-1] - date_series.iloc[0]
    ).days / 365.25

    if years <= 0:
        return np.nan

    if start_nav <= 0:
        return np.nan

    return (end_nav / start_nav) ** (1 / years) - 1


def max_drawdown(nav):

    nav = nav.replace(0, np.nan)

    running_max = nav.cummax()

    drawdown = nav / running_max - 1

    return drawdown.min()


def main():
    if not INPUT.exists():
        raise FileNotFoundError(f"{INPUT} not found")

    df = pd.read_csv(INPUT)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

    df = (
        df.dropna(subset=["date", "nav"])
          .sort_values(["scheme_code", "date"])
    )

    records = []

    for code, g in df.groupby("scheme_code"):
        g = g.reset_index(drop=True)
        if len(g) < 2:
            continue

        returns = (
    g["nav"]
    .pct_change()
    .replace([np.inf, -np.inf], np.nan)
    .dropna()
)

        ann_ret = annual_return(returns)
        ann_vol = annual_volatility(returns)

        sharpe = np.nan
        if pd.notna(ann_vol) and ann_vol > 0:
            sharpe = (ann_ret - RISK_FREE_RATE) / ann_vol

        downside = returns[returns < 0]
        sortino = np.nan
        if len(downside):
            down_vol = downside.std() * np.sqrt(252)
            if pd.notna(down_vol) and down_vol > 0:
                sortino = (ann_ret - RISK_FREE_RATE) / down_vol

        records.append({
            "scheme_code": code,
            "scheme_name": g["scheme_name"].iloc[0],
            "fund_house": g["fund_house"].iloc[0],
            "start_date": g["date"].min().date(),
            "end_date": g["date"].max().date(),
            "latest_nav": round(g["nav"].iloc[-1], 4),
            "cagr_pct": round(cagr(g["nav"], g["date"]) * 100, 2),
            "annual_return_pct": round(ann_ret * 100, 2),
            "volatility_pct": round(ann_vol * 100, 2),
            "sharpe_ratio": round(sharpe, 3) if pd.notna(sharpe) else np.nan,
            "sortino_ratio": round(sortino, 3) if pd.notna(sortino) else np.nan,
            "max_drawdown_pct": round(max_drawdown(g["nav"]) * 100, 2),
            "trading_days": len(g)
        })

    out = (
    pd.DataFrame(records)
      .replace([np.inf, -np.inf], np.nan)
      .sort_values("sharpe_ratio", ascending=False)
)
    out.to_csv(OUTPUT, index=False)

    print("=" * 70)
    print("SCHEME PERFORMANCE GENERATED")
    print("=" * 70)
    print(f"Schemes processed : {len(out)}")
    print(f"Saved to          : {OUTPUT}")
    print()
    print(
    out[
        [
            "scheme_name",
            "cagr_pct",
            "annual_volatility_pct",
            "sharpe_ratio",
            "sortino_ratio",
            "max_drawdown_pct",
            "trading_days"
        ]
    ].head(10)
)


if __name__ == "__main__":
    main()
