import json
from pathlib import Path
import pandas as pd


def load_bands(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_data(path):
    return pd.read_csv(path)


def parse_dates(series):
    return pd.to_datetime(series, errors="coerce")


def save_csv(df, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)


def save_json(data, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)