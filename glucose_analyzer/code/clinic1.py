import numpy as np
import pandas as pd

df = pd.read_csv("data/glucose_dataset.csv")
raw = df["glucose_value"]

empty_count = int(raw.isna().sum())
glucose = pd.to_numeric(raw, errors="coerce")
malformed_count = int((raw.notna() & glucose.isna()).sum())

impossible_mask = (glucose < 20) | (glucose > 1000)
impossible_count = int(impossible_mask.sum())
glucose = glucose.mask(impossible_mask, np.nan)

missing_pct = glucose.isna().mean() * 100

print("Total rows:", len(df))
print("Valid values:", int(glucose.notna().sum()))
print("Empty:", empty_count)
print("Malformed:", malformed_count)
print("Impossible:", impossible_count)
print(f"Missing/invalid percentage: {missing_pct:.2f}%")
print("Min:", round(float(glucose.min()), 2))
print("Max:", round(float(glucose.max()), 2))
print("Mean:", round(float(glucose.mean()), 2))