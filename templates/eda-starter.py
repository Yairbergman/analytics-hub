#!/usr/bin/env python3
"""EDA starter: profile a dataset before computing metrics.

Usage:
    python templates/eda-starter.py data/my_extract.csv --grain account_id,event_date --account-col account_id --value-col arr

Supports CSV and Parquet. Uses DuckDB for SQL profiling and pandas for display.
Keep data files outside git (raw exports are ignored by .gitignore).

Checks:
  1. Row count and column overview
  2. Grain uniqueness (duplicate rows on the declared key)
  3. Null rates per column
  4. Join fan-out helper (left vs right table on join keys)
  5. Top-N account concentration
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import duckdb
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from load_and_profile import load_csv  # keeps IDs and leading zeros intact


def load_relation(con: duckdb.DuckDBPyConnection, path: str, name: str) -> None:
    """Register a CSV or Parquet file as a DuckDB view."""
    p = Path(path)
    if not p.exists():
        sys.exit(f"File not found: {path}")
    suffix = p.suffix.lower()
    if suffix in {".csv", ".tsv", ".txt"}:
        con.register(name, load_csv(p, sep="," if suffix == ".csv" else "\t"))
        return
    if suffix not in {".parquet", ".pq"}:
        sys.exit(f"Unsupported file type: {suffix} (use .csv, .tsv or .parquet)")
    # Inline the path as a quoted literal (CREATE VIEW cannot take prepared parameters).
    literal = "'" + str(p).replace("'", "''") + "'"
    con.execute(f"CREATE OR REPLACE VIEW {name} AS SELECT * FROM read_parquet({literal})")


def q(con: duckdb.DuckDBPyConnection, sql: str) -> pd.DataFrame:
    return con.execute(sql).df()


def quote_ident(col: str) -> str:
    return '"' + col.replace('"', '""') + '"'


def profile_overview(con: duckdb.DuckDBPyConnection, table: str) -> None:
    rows = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    cols = q(con, f"DESCRIBE {table}")
    print(f"\n== Overview: {rows:,} rows, {len(cols)} columns ==")
    print(cols[["column_name", "column_type"]].to_string(index=False))


def null_rates(con: duckdb.DuckDBPyConnection, table: str) -> pd.DataFrame:
    cols = q(con, f"DESCRIBE {table}")["column_name"].tolist()
    parts = [
        "SELECT '" + c.replace("'", "''") + "' AS column_name, COUNT(*) AS rows, "
        f"COUNT(*) - COUNT({quote_ident(c)}) AS nulls, "
        f"ROUND(100.0 * (COUNT(*) - COUNT({quote_ident(c)})) / NULLIF(COUNT(*), 0), 2) AS null_pct "
        f"FROM {table}"
        for c in cols
    ]
    return q(con, " UNION ALL ".join(parts) + " ORDER BY null_pct DESC")


def grain_check(con: duckdb.DuckDBPyConnection, table: str, grain: list[str]) -> None:
    keys = ", ".join(quote_ident(c) for c in grain)
    res = q(
        con,
        f"""
        WITH g AS (
            SELECT {keys}, COUNT(*) AS n FROM {table} GROUP BY {keys}
        )
        SELECT (SELECT COUNT(*) FROM {table}) AS rows,
               COUNT(*) AS distinct_keys,
               SUM(CASE WHEN n > 1 THEN 1 ELSE 0 END) AS duplicated_keys,
               COALESCE(SUM(CASE WHEN n > 1 THEN n ELSE 0 END), 0) AS rows_in_duplicated_keys
        FROM g
        """,
    )
    status = "OK: grain is unique" if int(res["duplicated_keys"][0]) == 0 else "WARNING: grain has duplicates"
    print(f"\n== Grain check on ({', '.join(grain)}): {status} ==")
    print(res.to_string(index=False))


def join_fanout(
    con: duckdb.DuckDBPyConnection,
    left: str,
    right: str,
    keys: list[str],
    how: str = "LEFT",
) -> pd.DataFrame:
    """Compare row counts before/after a join and report duplicate keys on the right side.

    Fan-out happens when the right side has more than one row per join key.
    """
    on = " AND ".join(f"l.{quote_ident(k)} IS NOT DISTINCT FROM r.{quote_ident(k)}" for k in keys)
    kcols = ", ".join(quote_ident(k) for k in keys)
    return q(
        con,
        f"""
        SELECT
            (SELECT COUNT(*) FROM {left}) AS left_rows,
            (SELECT COUNT(*) FROM {right}) AS right_rows,
            (SELECT COUNT(*) FROM {left} l {how} JOIN {right} r ON {on}) AS joined_rows,
            (SELECT COUNT(*) FROM (
                SELECT {kcols} FROM {right} GROUP BY {kcols} HAVING COUNT(*) > 1
            )) AS right_duplicated_keys
        """,
    )


def top_account_concentration(
    con: duckdb.DuckDBPyConnection,
    table: str,
    account_col: str,
    value_col: str | None,
    top_n: int = 10,
) -> pd.DataFrame:
    a = quote_ident(account_col)
    measure = f"SUM({quote_ident(value_col)})" if value_col else "COUNT(*)"
    return q(
        con,
        f"""
        WITH per_account AS (
            SELECT {a} AS account, {measure} AS value FROM {table} GROUP BY {a}
        ),
        ranked AS (
            SELECT account, value, ROW_NUMBER() OVER (ORDER BY value DESC NULLS LAST) AS rk,
                   SUM(value) OVER () AS total
            FROM per_account
        )
        SELECT rk, account, value, ROUND(100.0 * value / NULLIF(total, 0), 2) AS share_pct,
               ROUND(100.0 * SUM(value) OVER (ORDER BY rk) / NULLIF(total, 0), 2) AS cumulative_share_pct
        FROM ranked
        WHERE rk <= {int(top_n)}
        ORDER BY rk
        """,
    )


def parse_list(value: str | None) -> list[str]:
    return [c.strip() for c in value.split(",") if c.strip()] if value else []


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path", help="CSV or Parquet file to profile")
    ap.add_argument("--grain", help="Comma-separated columns that should be unique (one row per ...)")
    ap.add_argument("--account-col", help="Account/customer column for top-N concentration")
    ap.add_argument("--value-col", help="Numeric column to sum for concentration (default: row count)")
    ap.add_argument("--top-n", type=int, default=10)
    ap.add_argument("--join-path", help="Second file to check join fan-out against")
    ap.add_argument("--join-keys", help="Comma-separated join keys (used with --join-path)")
    ap.add_argument("--join-how", default="LEFT", choices=["LEFT", "INNER", "FULL", "RIGHT"])
    args = ap.parse_args()

    pd.set_option("display.width", 160)
    pd.set_option("display.max_columns", 50)

    con = duckdb.connect()
    load_relation(con, args.path, "t")

    profile_overview(con, "t")

    print("\n== Null rates ==")
    print(null_rates(con, "t").to_string(index=False))

    grain = parse_list(args.grain)
    if grain:
        grain_check(con, "t", grain)
    else:
        print("\n== Grain check skipped (pass --grain) ==")

    if args.account_col:
        label = args.value_col or "row count"
        print(f"\n== Top {args.top_n} accounts by {label} ==")
        print(top_account_concentration(con, "t", args.account_col, args.value_col, args.top_n).to_string(index=False))

    if args.join_path:
        keys = parse_list(args.join_keys)
        if not keys:
            sys.exit("--join-path requires --join-keys")
        load_relation(con, args.join_path, "r")
        print(f"\n== Join fan-out ({args.join_how} join on {', '.join(keys)}) ==")
        print(join_fanout(con, "t", "r", keys, args.join_how).to_string(index=False))
        print("If joined_rows > left_rows on a LEFT join, the right side fans out the left table.")


if __name__ == "__main__":
    main()
