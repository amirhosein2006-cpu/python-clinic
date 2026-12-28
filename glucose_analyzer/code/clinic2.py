import numpy as np
import pandas as pd
from calculations import classify_glucose, clean_glucose
from utils import load_bands

bands_config = load_bands("config/bands.json")
bands = bands_config["bands"]

df = pd.read_csv("data/glucose_dataset.csv")
glucose = clean_glucose(df["glucose_value"])
labels = glucose.apply(lambda v: classify_glucose(v, bands))

valid_total = int(labels.notna().sum())
print("Total rows:", len(df))
print("Valid classified values:", valid_total)

for band in bands:
    name = band["name"]
    count = int((labels == name).sum())
    pct = (count / valid_total * 100) if valid_total > 0 else 0.0
    print(f"  - {name}: {count} ({pct:.2f}%)")

def count_consecutive_events(series, target_label):
    is_target = (series == target_label).to_numpy()
    if len(is_target) == 0:
        return 0
    starts = is_target & ~np.r_[False, is_target[:-1]]
    return int(starts.sum())

print("Low events:", count_consecutive_events(labels, "low"))
print("High events:", count_consecutive_events(labels, "high"))

if valid_total > 0:
    min_idx = glucose.idxmin()
    max_idx = glucose.idxmax()
    print("Min reading:", round(float(glucose.loc[min_idx]), 2), df.loc[min_idx].to_dict())
    print("Max reading:", round(float(glucose.loc[max_idx]), 2), df.loc[max_idx].to_dict())