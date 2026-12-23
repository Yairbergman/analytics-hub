#!/usr/bin/env python3
"""Load a CSV, print a quick data profile, and save a cleaned copy.

Usage:
    python3 scripts/load_and_profile.py data/raw/dataset.csv
    python3 scripts/load_and_profile.py data/raw/dataset.csv --id-col customer_id
    python3 scripts/load_and_profile.py data/raw/dataset.csv --output-dir data/cleaned

Profile: shape, dtypes, null counts (%), exact duplicate rows, unique ID check.
Cleaning: snake_case column names, strip whitespace in text columns,
write <stem>_cleaned.csv to the output dir. Exact duplicate rows are reported and kept,
unless --drop-duplicates is passed (after Yair approves).

IDs are kept as text (see load_csv), so leading zeros and long IDs survive.
The notebooks import load_csv and to_snake_case from this file.
"""

import argparse
import re
import sys
from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]


def to_snake_case(name: str) -> str:
    """'Customer ID' -> 'customer_id', 'OrderDate' -> 'order_date'."""
    s = str(name).strip()
    s = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", s)
    s = re.sub(r"[^0-9a-zA-Z]+", "_", s)
    return re.sub(r"_+", "_", s).strip("_").lower()


def make_unique(names):
    """Append _2, _3 ... if snake_case normalization created duplicate names."""
    seen, out = {}, []
    for n in names:
        if n in seen:
            seen[n] += 1
            out.append(f"{n}_{seen[n]}")
        else:
            seen[n] = 1
            out.append(n)
    return out


def detect_id_column(columns):
    """Pick 'id' if present, else the first column ending in '_id'."""
    if "id" in columns:
        return "id"
    for c in columns:
        if c.endswith("_id"):
            return c
    return None


def infer_column(s: pd.Series, name: str) -> pd.Series:
    """Give a text column a type only when no information is lost."""
    vals = s.dropna().str.strip()
    vals = vals[vals != ""]
    snake = to_snake_case(name)
    if vals.empty or snake == "id" or snake.endswith("_id"):
        return s
    if vals.str.lower().isin(["true", "false"]).all():
        return s.str.strip().str.lower().map({"true": True, "false": False}).astype("boolean")
    # Leading zeros (zip codes, account numbers) and 16+ digit numbers stay text.
    if vals.str.match(r"[+-]?0\d").any() or vals.str.fullmatch(r"[+-]?\d{16,}").any():
        return s
    if pd.to_numeric(vals, errors="coerce").isna().any():
        return s
    num = pd.to_numeric(s.str.strip().replace("", None), errors="coerce")
    # Int64 holds nulls, so 5 does not turn into 5.0 when a column has gaps.
    return num.astype("Int64") if vals.str.fullmatch(r"[+-]?\d+").all() else num


def load_csv(path, **kwargs) -> pd.DataFrame:
    """Read a CSV without damaging IDs. Use this instead of pd.read_csv."""
    df = pd.read_csv(path, dtype=str, **kwargs)
    return pd.DataFrame({c: infer_column(df[c], c) for c in df.columns})


def text_columns(df: pd.DataFrame):
    return [c for c in df.columns if df[c].dtype == object or pd.api.types.is_string_dtype(df[c])]


def profile(df: pd.DataFrame, id_col):
    rows, cols = df.shape
    print("=" * 60)
    print("DATA PROFILE")
    print("=" * 60)
    print(f"Shape: {rows:,} rows x {cols} columns\n")

    nulls = df.isna().sum()
    summary = pd.DataFrame({
        "dtype": df.dtypes.astype(str),
        "nulls": nulls,
        "null_pct": (nulls / rows * 100).round(2) if rows else 0.0,
        "unique": df.nunique(dropna=True),
    })
    print("Columns (dtype, nulls, null %, distinct values):")
    print(summary.to_string())
    print(f"\nTotal null cells: {int(nulls.sum()):,}")

    dups = int(df.duplicated().sum())
    print(f"Exact duplicate rows: {dups:,}")

    print("\nUnique ID check:")
    if id_col is None:
        print("  No ID column detected (looked for 'id' or '*_id'). Pass --id-col to check one.")
    elif id_col not in df.columns:
        print(f"  Column '{id_col}' not found. Available: {list(df.columns)}")
    else:
        distinct = int(df[id_col].nunique(dropna=True))
        null_ids = int(df[id_col].isna().sum())
        dup_ids = rows - null_ids - distinct
        status = "UNIQUE" if dup_ids == 0 and null_ids == 0 else "NOT UNIQUE"
        print(f"  Column checked: '{id_col}' -> {status}")
        print(f"  rows={rows:,}  distinct={distinct:,}  duplicated_ids={dup_ids:,}  null_ids={null_ids:,}")

    numeric = df.select_dtypes("number")
    if not numeric.empty:
        print("\nNumeric summary:")
        print(numeric.describe().T.round(2).to_string())
    print()


def clean(df: pd.DataFrame, drop_duplicates=False):
    out = df.copy()
    before_cols = list(out.columns)
    out.columns = make_unique([to_snake_case(c) for c in out.columns])
    renamed = sum(a != b for a, b in zip(before_cols, out.columns))

    stripped = 0
    for c in text_columns(out):
        before = out[c].copy()
        out[c] = out[c].map(lambda v: v.strip() if isinstance(v, str) else v)
        out[c] = out[c].replace("", pd.NA)  # blank strings -> missing
        stripped += int((before.fillna("\0") != out[c].fillna("\0")).sum())

    rows_before = len(out)
    dups = int(out.duplicated().sum())
    if drop_duplicates:
        out = out.drop_duplicates().reset_index(drop=True)
    removed = rows_before - len(out)

    print("=" * 60)
    print("CLEANING SUMMARY")
    print("=" * 60)
    print(f"Columns renamed to snake_case: {renamed}")
    print(f"Text cells trimmed / blank -> missing: {stripped:,}")
    print(f"Exact duplicate rows after trimming: {dups:,} ({'dropped' if drop_duplicates else 'kept, ask before dropping'})")
    print(f"Rows: {rows_before:,} -> {len(out):,}")
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description="Profile a CSV and save a cleaned copy.")
    parser.add_argument("csv_path", help="Path to the input CSV")
    parser.add_argument("--id-col", help="ID column to check for uniqueness (after snake_case)")
    parser.add_argument("--output-dir", default=str(REPO_ROOT / "data" / "cleaned"),
                        help="Where to write <stem>_cleaned.csv (default: data/cleaned)")
    parser.add_argument("--drop-duplicates", action="store_true",
                        help="Drop exact duplicate rows (only after approval)")
    args = parser.parse_args(argv)

    path = Path(args.csv_path)
    if not path.is_file():
        sys.exit(f"Error: file not found: {path}")

    df = load_csv(path)
    print(f"Loaded: {path}\n")

    # Work on snake_case names so --id-col and auto-detection match consistently.
    prof = df.copy()
    prof.columns = make_unique([to_snake_case(c) for c in prof.columns])

    if args.id_col:
        id_col = to_snake_case(args.id_col)
        source = "provided via --id-col"
    else:
        id_col = detect_id_column(list(prof.columns))
        source = "auto-detected"
    if id_col:
        print(f"ID column ({source}): {id_col}")

    profile(prof, id_col)
    cleaned = clean(df, args.drop_duplicates)

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{path.stem}_cleaned.csv"
    cleaned.to_csv(out_path, index=False)
    print(f"Saved cleaned copy: {out_path}")


if __name__ == "__main__":
    main()
