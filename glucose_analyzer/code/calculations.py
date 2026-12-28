import numpy as np
import pandas as pd


def clean_glucose(series):
    num = pd.to_numeric(series, errors="coerce")
    bad = (num < 20) | (num > 1000)
    return num.mask(bad, np.nan)


def classify_glucose(value, bands):
    if pd.isna(value):
        return None
    for b in bands:
        low_ok = True if b.get("min") is None else value >= b["min"]
        high_ok = True if b.get("max") is None else value < b["max"]
        if low_ok and high_ok:
            return b["name"]
    return None


def basic_stats(series):
    clean = series.dropna()
    if clean.empty:
        return {"min": None, "max": None, "mean": None}
    return {
        "min": round(float(clean.min()), 2),
        "max": round(float(clean.max()), 2),
        "mean": round(float(clean.mean()), 2),
    }


def band_counts(series, bands):
    valid = series.dropna()
    total = len(valid)
    result = {}
    for b in bands:
        name = b["name"]
        count = int((valid == name).sum())
        percent = round((count / total) * 100, 2) if total else 0.0
        result[name] = {"count": count, "percent": percent}
    return result


def count_events(series, target):
    mask = (series == target).to_numpy()
    if len(mask) == 0:
        return 0
    starts = mask & ~np.r_[False, mask[:-1]]
    return int(starts.sum())


def daily_summary(dates, values):
    df = pd.DataFrame({"date": dates.dt.date, "glucose": values}).dropna()
    return (
        df.groupby("date", as_index=False)["glucose"]
        .agg(count="count", min="min", max="max", mean="mean")
        .round(2)
    )