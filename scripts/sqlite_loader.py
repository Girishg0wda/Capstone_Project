from pathlib import Path
import sqlite3
import pandas as pd

BASE = Path(__file__).resolve().parent.parent

RAW = BASE / "data" / "raw"
PROCESSED = BASE / "data" / "processed"
SQL = BASE / "sql"
DB_DIR = BASE / "data" / "db"

DB_DIR.mkdir(parents=True, exist_ok=True)

DB = DB_DIR / "bluestock_mf.db"


def create_database():
    conn = sqlite3.connect(DB)
    with open(SQL / "schema.sql", "r", encoding="utf-8") as f:
        conn.executescript(f.read())
    return conn


def build_dim_date(nav, txn):

    nav["date"] = pd.to_datetime(nav["date"]).dt.normalize()
    txn["transaction_date"] = pd.to_datetime(txn["transaction_date"]).dt.normalize()

    start_date = min(
        nav["date"].min(),
        txn["transaction_date"].min()
    )

    end_date = max(
        nav["date"].max(),
        txn["transaction_date"].max()
    )

    dates = pd.date_range(
        start=start_date,
        end=end_date,
        freq="D"
    )

    dim = pd.DataFrame({
        "full_date": dates
    })

    dim["date_id"] = range(1, len(dim) + 1)
    dim["day"] = dim["full_date"].dt.day
    dim["month"] = dim["full_date"].dt.month
    dim["month_name"] = dim["full_date"].dt.month_name()
    dim["quarter"] = dim["full_date"].dt.quarter
    dim["year"] = dim["full_date"].dt.year
    dim["weekday"] = dim["full_date"].dt.day_name()

    return dim


def main():
    conn = create_database()

    fund = pd.read_csv(PROCESSED / "fund_master_final.csv")
    nav = pd.read_csv(RAW / "nav_history.csv")
    nav["date"] = pd.to_datetime(nav["date"])

    perf = pd.read_csv(PROCESSED / "scheme_performance.csv")
    txn = pd.read_csv(RAW / "investor_transactions.csv")

    # Optional AUM
    aum_path = RAW / "aum.csv"
    aum = pd.read_csv(aum_path) if aum_path.exists() else pd.DataFrame(
        columns=["fund_house", "average_aum_excl_fof", "fof_domestic_aum"]
    )

    dim_fund = fund[["scheme_code", "scheme_name", "fund_house", "category"]].copy()

    dim_date = build_dim_date(nav, txn)

    nav = nav.merge(dim_date[["full_date", "date_id"]],
                    left_on="date",
                    right_on="full_date",
                    how="left")

    fact_nav = nav[["scheme_code", "date_id", "nav"]].copy()

    txn["transaction_date"] = pd.to_datetime(txn["transaction_date"])
    txn = txn.merge(dim_date[["full_date", "date_id"]],
                    left_on="transaction_date",
                    right_on="full_date",
                    how="left")

    fact_txn = txn[[
        "transaction_id",
        "investor_id",
        "scheme_code",
        "date_id",
        "transaction_type",
        "amount",
        "units",
        "channel",
        "status"
    ]].copy()

    dim_fund.to_sql("dim_fund", conn, if_exists="append", index=False)
    dim_date.to_sql("dim_date", conn, if_exists="append", index=False)
    fact_nav.to_sql("fact_nav", conn, if_exists="append", index=False)
    fact_txn.to_sql("fact_transactions", conn, if_exists="append", index=False)
    perf = perf[
    [
        "scheme_code",
        "latest_nav",
        "cagr_pct",
        "annual_return_pct",
        "annual_volatility_pct",
        "sharpe_ratio",
        "sortino_ratio",
        "max_drawdown_pct",
        "trading_days",
    ]
]

    print("\nPerformance DataFrame")
    print(perf.head())
    print("Rows:", len(perf))

    perf.to_sql(
        "fact_performance",
        conn,
        if_exists="append",
        index=False,
    )
    if not aum.empty:
        aum.to_sql("fact_aum", conn, if_exists="append", index=False)

    print("="*60)
    print("ROW COUNT VALIDATION")
    print("="*60)

    checks = [
        ("dim_fund", len(dim_fund)),
        ("dim_date", len(dim_date)),
        ("fact_nav", len(fact_nav)),
        ("fact_transactions", len(fact_txn)),
        ("fact_performance", len(perf)),
    ]

    cur = conn.cursor()
    for table, expected in checks:
        cur.execute(f"SELECT COUNT(*) FROM {table}")
        actual = cur.fetchone()[0]
        status = "PASS" if actual == expected else "FAIL"
        print(f"{table:20} CSV={expected:8} DB={actual:8} {status}")

    conn.close()
    print(f"\nDatabase created: {DB}")


if __name__ == "__main__":
    main()
