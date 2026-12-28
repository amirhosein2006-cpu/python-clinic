import pandas as pd
from utils import save_json

df = pd.read_csv("data/glucose_dataset.csv", keep_default_na=False)
dup_mask = df.duplicated(subset=["participant_id", "timestamp", "glucose_value"])

raw_val = df["glucose_value"].astype(str).str.strip()
num_val = pd.to_numeric(raw_val, errors="coerce")
invalid_dates = pd.to_datetime(df["timestamp"], errors="coerce").isna()
unit_mismatch = df["unit"].astype(str).str.strip() != "mg/dL"

report = {
    "total_rows": len(df),
    "duplicates": int(dup_mask.sum()),
    "empty_values": int((raw_val == "").sum()),
    "malformed_values": int(((raw_val != "") & num_val.isna()).sum()),
    "impossible_values": int(((num_val < 20) | (num_val > 1000)).sum()),
    "invalid_dates": int(invalid_dates.sum()),
    "unit_mismatch": int(unit_mismatch.sum()),
}

for key, value in report.items():
    print(f"{key}: {value}")

save_json(report, "outputs/clinic4_quality_report.json")
print("Saved outputs/clinic4_quality_report.json")