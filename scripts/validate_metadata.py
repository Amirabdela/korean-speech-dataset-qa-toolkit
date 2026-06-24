import pandas as pd

df = pd.read_csv("data/metadata.csv")

print("=== Dataset Report ===")
print(f"Total rows: {len(df)}")
print(f"Duplicate rows: {df.duplicated().sum()}")

print("\nMissing values:")
print(df.isnull().sum())