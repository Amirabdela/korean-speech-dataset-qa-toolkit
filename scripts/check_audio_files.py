import os
import pandas as pd

df = pd.read_csv("data/metadata.csv")

missing = []

for filename in df["audio_file"]:
    path = os.path.join("audio", filename)
    if not os.path.exists(path):
        missing.append(filename)

print("=== Audio File Check ===")
print(f"Total files in metadata: {len(df)}")
print(f"Missing files: {len(missing)}")

if missing:
    print("\nMissing recordings:")
    for file in missing:
        print(f"- {file}")