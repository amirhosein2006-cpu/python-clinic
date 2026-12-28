from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from calculations import band_counts, classify_glucose, clean_glucose, daily_summary
from utils import load_bands, load_data, parse_dates, save_csv

bands = load_bands("config/bands.json")["bands"]
df = load_data("data/glucose_dataset.csv")

df = df.drop_duplicates(subset=["participant_id", "timestamp", "glucose_value"])
df = df[df["unit"].astype(str).str.strip() == "mg/dL"]

df["dt"] = parse_dates(df["timestamp"])
df["glucose"] = clean_glucose(df["glucose_value"])
df = df.dropna(subset=["dt", "glucose"])

df["hour"] = df["dt"].dt.hour
df["band"] = [classify_glucose(v, bands) for v in df["glucose"]]

daily = daily_summary(df["dt"], df["glucose"])
hourly = (
    df.groupby("hour", as_index=False)["glucose"]
    .agg(count="count", min="min", max="max", mean="mean")
    .round(2)
)

rows = []
for pid, group in df.groupby("participant_id"):
    counts = band_counts(group["band"], bands)
    rows.append({
        "participant_id": pid,
        "count": len(group),
        "min": round(float(group["glucose"].min()), 2),
        "max": round(float(group["glucose"].max()), 2),
        "mean": round(float(group["glucose"].mean()), 2),
        "low": counts["low"]["count"],
        "target": counts["target"]["count"],
        "high": counts["high"]["count"],
    })
participants = pd.DataFrame(rows)

print(participants.to_string(index=False))

Path("outputs").mkdir(exist_ok=True)
save_csv(daily, "outputs/clinic5_daily.csv")
save_csv(hourly, "outputs/clinic5_hourly.csv")
save_csv(participants, "outputs/clinic5_participants.csv")

plt.figure(figsize=(8, 4))
plt.hist(df["glucose"], bins=15, edgecolor="black")
plt.xlabel("Glucose (mg/dL)")
plt.ylabel("Count")
plt.title("Glucose Distribution")
plt.tight_layout()
plt.savefig("outputs/clinic5_glucose_hist.png")
plt.close()