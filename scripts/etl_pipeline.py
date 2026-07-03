from pathlib import Path
import pandas as pd

# =====================================================
# Project Paths
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

RAW_DIR.mkdir(exist_ok=True)
PROCESSED_DIR.mkdir(exist_ok=True)

NAVALL_FILE = RAW_DIR / "NAVAll.txt"

# =====================================================
# STEP 1 : Parse NAVAll.txt
# =====================================================

def parse_navall():

    records = []

    current_category = None
    current_fund_house = None

    with open(NAVALL_FILE, encoding="utf-8") as f:
        lines = f.readlines()

    for line in lines:

        line = line.strip()

        if line == "":
            continue

        if line.startswith("Scheme Code"):
            continue

        # Category
        if line.startswith("Open Ended") or \
           line.startswith("Close Ended") or \
           line.startswith("Interval Fund"):

            current_category = line
            continue

        # Scheme Row
        if ";" in line:

            parts = line.split(";")

            if len(parts) != 6:
                continue

            records.append({
                "scheme_code": int(parts[0]),
                "isin_growth": parts[1],
                "isin_reinvestment": parts[2],
                "scheme_name": parts[3],
                "nav": float(parts[4]),
                "nav_date": parts[5],
                "fund_house": current_fund_house,
                "category": current_category
            })

            continue

        # Fund House
        current_fund_house = line

    return pd.DataFrame(records)

# =====================================================
# STEP 2 : Filter Required Funds
# =====================================================
def filter_equity_funds(df):

    print("\nFiltering Equity Direct Growth Funds...\n")

    # Keep only Equity schemes
    df = df[df["category"].str.contains("Equity", case=False, na=False)]

    # Keep Direct plans
    df = df[df["scheme_name"].str.contains("Direct", case=False, na=False)]

    # Keep Growth plans
    growth_keywords = [
        "Growth",
        "Growth Option",
        "Growth Plan"
    ]

    growth_pattern = "|".join(growth_keywords)

    df = df[
        df["scheme_name"].str.contains(
            growth_pattern,
            case=False,
            na=False
        )
    ]

    # Remove unwanted variants
    remove_keywords = [
        "IDCW",
        "Dividend",
        "Bonus",
        "Daily",
        "Weekly",
        "Monthly",
        "Quarterly",
        "Segregated"
    ]

    remove_pattern = "|".join(remove_keywords)

    df = df[
        ~df["scheme_name"].str.contains(
            remove_pattern,
            case=False,
            na=False
        )
    ]

    df = df.drop_duplicates(subset="scheme_code")

    df = df.sort_values(
        ["fund_house", "scheme_name"]
    ).reset_index(drop=True)

    print(f"Remaining Schemes : {len(df)}")

    return df

def create_final_universe(df):

    print("\nCreating Final 40 Fund Universe...\n")

    categories = {
        "Large Cap": (
            "Open Ended Schemes(Equity Scheme - Large Cap Fund)",
            10
        ),

        "Mid Cap": (
            "Open Ended Schemes(Equity Scheme - Mid Cap Fund)",
            10
        ),

        "Small Cap": (
            "Open Ended Schemes(Equity Scheme - Small Cap Fund)",
            10
        ),

        "Flexi Cap": (
            "Open Ended Schemes(Equity Scheme - Flexi Cap Fund)",
            5
        ),

        "ELSS": (
            "Open Ended Schemes(Equity Scheme - ELSS)",
            5
        )
    }

    final = []

    for name, (category, limit) in categories.items():

        temp = (
            df[df["category"] == category]
            .sort_values(["fund_house", "scheme_name"])
            .head(limit)
        )

        print(f"{name:<12} : {len(temp)}")

        final.append(temp)

    final = pd.concat(final, ignore_index=True)

    print("\nTotal Selected :", len(final))

    return final

# =====================================================
# STEP 3 : Save
# =====================================================

def save_outputs(df_all, df_filtered):

    df_all.to_csv(RAW_DIR / "fund_master.csv", index=False)

    df_filtered.to_csv(
        PROCESSED_DIR / "fund_master_filtered.csv",
        index=False
    )

# =====================================================
# MAIN
# =====================================================

def main():

    print("="*80)
    print("BLUESTOCK MF ETL")
    print("="*80)

    df = parse_navall()

    print(f"\nTotal Schemes : {len(df)}")

    filtered = filter_equity_funds(df)

    final = create_final_universe(filtered)

    df.to_csv(RAW_DIR / "fund_master.csv", index=False)

    filtered.to_csv(
        PROCESSED_DIR / "fund_master_filtered.csv",
        index=False
    )

    final.to_csv(
        PROCESSED_DIR / "fund_master_final.csv",
        index=False
    )

    print()

    print(final[
        [
            "scheme_code",
            "scheme_name",
            "fund_house",
            "category"
        ]
    ])

    print("\nSaved Successfully")

    print(RAW_DIR/"fund_master.csv")
    print(PROCESSED_DIR/"fund_master_filtered.csv")


if __name__ == "__main__":
    main()

# import pandas as pd

# df = pd.read_csv("data/processed/fund_master_filtered.csv")

# print(df["category"].value_counts())