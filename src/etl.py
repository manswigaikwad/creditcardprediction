import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
RAW = BASE / "data" / "raw"
PROCESSED = BASE / "data" / "processed"
PROCESSED.mkdir(parents=True, exist_ok=True)

def load_raw(path=None):
    if path is None:
        path = RAW / "UCI_Credit_Card.csv"
    return pd.read_csv(path)

def clean(df):
    print(df.columns)

    if 'EDUCATION' in df.columns:
        df['EDUCATION'] = df['EDUCATION'].replace({0:4, 5:4, 6:4})

    df = df.drop_duplicates()
    df = df.dropna()
    return df

def save_processed(df, name="cleaned.csv"):
    df.to_csv(PROCESSED / name, index=False)

def main():
    df = load_raw()
    print("Raw shape:", df.shape)
    df = clean(df)
    print(df.head())
    save_processed(df)

if __name__ == "__main__":
    main()
