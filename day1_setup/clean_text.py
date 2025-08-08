import pandas as pd

def clean_people_csv(in_path="day1_setup/people.csv", out_path="day1_setup/people_clean.csv"):
    df = pd.read_csv(in_path)

    # standardize column names
    df.columns = [c.strip().lower() for c in df.columns]

    # coerce age to numeric and fill missing with median
    if "age" in df.columns:
        df["age"] = pd.to_numeric(df["age"], errors="coerce")
        df["age"] = df["age"].fillna(df["age"].median())

    # normalize name/city
    for col in ("name", "city"):
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.title()

    df.to_csv(out_path, index=False)
    print(f"Saved cleaned data -> {out_path}")

if __name__ == "__main__":
    clean_people_csv()
