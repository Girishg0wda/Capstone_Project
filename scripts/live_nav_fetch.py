<<<<<<< HEAD


from pathlib import Path
import time
import requests
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

INPUT_FILE = PROCESSED_DIR / "fund_master_final.csv"
OUTPUT_FILE = RAW_DIR / "nav_history.csv"
FAILED_FILE = RAW_DIR / "failed_downloads.csv"

API = "https://api.mfapi.in/mf/{}"

MAX_RETRIES = 3
TIMEOUT = 20
DELAY = 0.5


def fetch_history(code: int):
    url = API.format(code)

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            r = requests.get(url, timeout=TIMEOUT)
            r.raise_for_status()

            payload = r.json()

            meta = payload.get("meta", {})
            history = payload.get("data", [])

            if not history:
                return None

            df = pd.DataFrame(history)

            df["scheme_code"] = meta.get("scheme_code", code)
            df["scheme_name"] = meta.get("scheme_name")
            df["fund_house"] = meta.get("fund_house")
            df["scheme_type"] = meta.get("scheme_type")
            df["scheme_category"] = meta.get("scheme_category")

            return df

        except Exception:
            if attempt == MAX_RETRIES:
                return None
            time.sleep(2)


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"{INPUT_FILE} not found")

    funds = pd.read_csv(INPUT_FILE)

    all_frames = []
    failed = []

    total = len(funds)

    print("=" * 70)
    print("Downloading NAV History")
    print("=" * 70)

    for i, row in enumerate(funds.itertuples(index=False), start=1):
        code = int(row.scheme_code)

        print(f"[{i:02d}/{total}] {row.scheme_name}")

        df = fetch_history(code)

        if df is None:
            print("   FAILED")
            failed.append({
                "scheme_code": code,
                "scheme_name": row.scheme_name
            })
        else:
            print(f"   {len(df):,} records")
            all_frames.append(df)

        time.sleep(DELAY)

    if not all_frames:
        raise RuntimeError("No NAV data downloaded.")

    nav = pd.concat(all_frames, ignore_index=True)

    nav["date"] = pd.to_datetime(
        nav["date"],
        format="%d-%m-%Y",
        errors="coerce"
    )

    nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")

    nav = (
        nav.dropna(subset=["date", "nav"])
           .drop_duplicates(["scheme_code", "date"])
           .sort_values(["scheme_code", "date"])
           .reset_index(drop=True)
    )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    nav.to_csv(OUTPUT_FILE, index=False)

    if failed:
        pd.DataFrame(failed).to_csv(FAILED_FILE, index=False)

    print("\n" + "=" * 70)
    print("DOWNLOAD COMPLETE")
    print("=" * 70)
    print(f"Funds attempted : {total}")
    print(f"Funds succeeded : {len(all_frames)}")
    print(f"Funds failed    : {len(failed)}")
    print(f"Rows downloaded : {len(nav):,}")
    print(f"Saved           : {OUTPUT_FILE}")

    if failed:
        print(f"Failed log      : {FAILED_FILE}")


if __name__ == "__main__":
    main()
=======
import requests
import pandas as pd
import os

os.makedirs("data/raw", exist_ok=True)

scheme_code = "125497"

url = f"https://api.mfapi.in/mf/{scheme_code}"

response = requests.get(url)

data = response.json()

nav_df = pd.DataFrame(data["data"])

print(nav_df.head())

nav_df.to_csv(
    "data/raw/hdfc_top100_nav.csv",
    index=False
)

print("NAV data saved successfully!")
>>>>>>> 5c0619b9d2b2b3e48758d8951ed8853af8da4a58
