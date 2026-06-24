import pandas as pd

fund_master = pd.read_csv(
    "data/raw/fund_master.csv"
)

codes = set(
    fund_master["amfi_code"]
)

print("Total AMFI Codes:", len(codes))

print("\nCodes:")
for code in sorted(codes):
    print(code)

print("\nValidation Complete")