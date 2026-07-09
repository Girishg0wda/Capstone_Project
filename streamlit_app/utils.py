from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

RAW = BASE_DIR / "data" / "raw"
PROCESSED = BASE_DIR / "data" / "processed"


def load_data():
    fund = pd.read_csv(PROCESSED / "fund_master_final.csv")
    nav = pd.read_csv(RAW / "nav_history.csv")
    perf = pd.read_csv(PROCESSED / "scheme_performance.csv")
    txn = pd.read_csv(RAW / "investor_transactions.csv")
    risk = pd.read_csv(PROCESSED / "risk_metrics.csv")
    rec = pd.read_csv(PROCESSED / "fund_recommendations.csv")

    nav["date"] = pd.to_datetime(nav["date"])

    return fund, nav, perf, txn, risk, rec