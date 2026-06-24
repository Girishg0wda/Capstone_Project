import pandas as pd

df = pd.read_csv("data/raw/fund_master.csv")

print(df.head())

print("\nFund Houses")
print(df["fund_house"].unique())

print("\nCategories")
print(df["category"].unique())

print("\nRisk Grades")
print(df["risk_grade"].unique())