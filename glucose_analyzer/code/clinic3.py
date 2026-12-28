from calculations import (
    band_counts,
    basic_stats,
    classify_glucose,
    clean_glucose,
    count_events,
    daily_summary,
)
from utils import load_bands, load_data, parse_dates, save_json

try:
    bands = load_bands("config/bands.json")["bands"]
    df = load_data("data/glucose_dataset.csv")
except (FileNotFoundError, ValueError, KeyError) as e:
    raise SystemExit(f"Error loading input files: {e}")

df["dt"] = parse_dates(df["timestamp"])
df["glucose"] = clean_glucose(df["glucose_value"])
df = df.sort_values(by=["participant_id", "dt"])
df["band"] = [classify_glucose(v, bands) for v in df["glucose"]]

stats = basic_stats(df["glucose"])
counts = band_counts(df["band"], bands)
daily = daily_summary(df["dt"], df["glucose"])

summary = {
    "total_rows": len(df),
    "valid_values": int(df["glucose"].notna().sum()),
    "invalid_dates": int(df["dt"].isna().sum()),
    "stats": stats,
    "band_counts": counts,
    "low_events": count_events(df["band"], "low"),
    "high_events": count_events(df["band"], "high"),
}

print("Stats:", stats)
print("Bands:", counts)
print(daily.to_string(index=False))

save_json(summary, "outputs/clinic3_summary.json")
print("Saved: outputs/clinic3_summary.json")