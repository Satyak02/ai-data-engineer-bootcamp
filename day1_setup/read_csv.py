import pandas as pd

df = pd.read_csv("day1_setup/people.csv")
print("Rows:", len(df))
print("\nHead:\n", df.head())
print("\nNull counts:\n", df.isna().sum())
