import pandas as pd
from pathlib import Path


def load_file(filepath):
    path = Path(filepath)
    ext = path.suffix.lower()

    if ext == ".csv":
        # try a couple common encodings, clients send all sorts of garbage
        for enc in ("utf-8", "latin-1", "cp1252"):
            try:
                return pd.read_csv(filepath, encoding=enc)
            except UnicodeDecodeError:
                continue
        raise ValueError(f"Couldn't decode {filepath}")

    elif ext in (".xlsx", ".xls"):
        return pd.read_excel(filepath)

    else:
        raise ValueError(f"Unsupported file type: {ext}")


def get_stats(df):
    stats = {
        "rows": len(df),
        "columns": len(df.columns),
        "column_names": list(df.columns),
        "numeric_stats": {},
    }

    numeric_cols = df.select_dtypes(include="number").columns
    for col in numeric_cols:
        series = df[col].dropna()
        if len(series) == 0:
            continue
        stats["numeric_stats"][col] = {
            "sum": round(series.sum(), 2),
            "avg": round(series.mean(), 2),
            "min": round(series.min(), 2),
            "max": round(series.max(), 2),
            "nulls": int(df[col].isna().sum()),
        }

    return stats


def process_file(filepath):
    df = load_file(filepath)
    stats = get_stats(df)
    stats["filename"] = Path(filepath).name
    return stats
