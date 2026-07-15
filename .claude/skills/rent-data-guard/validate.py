#!/usr/bin/env python3
"""
rent-data-guard / validate.py  (HARD GATE)

Enforces Alberta Rent Watch's fixed rules BEFORE any rent level, growth, trend,
or provincial baseline is computed. Mirrors the fire project's incident-data-guard:
a rule enforced in code, not hoped for.

Exit 0 = clean & safe to compute. Exit 1 = a rule was violated.

Usage:
    python validate.py <csv>                              # validate
    python validate.py <csv> --unit "2 - bedroom" --year 2025   # like-for-like N
    python validate.py <csv> --clean out.csv              # validate + write rows
"""
import sys
import argparse
import pandas as pd

# --- FIXED RULES (CLAUDE.md sec.2/sec.5 + Knowledge/data-cautions.md) ---
UNIT_COL = "Rental Unit Type"          # the ONLY valid unit-type column
TRAP_COL = "IndicatorSummaryDescription"  # says "(2-bedroom units)" on every row
KEY_COLS = ["CSD", "Period", UNIT_COL]
MIN_TREND_YEARS = 5


def validate(path, unit=None, year=None, clean_out=None):
    df = pd.read_csv(path)
    n0 = len(df)
    report, violations = [], 0

    # Rule 0: required columns
    required = {"CSD", "Period", UNIT_COL, "OriginalValue"}
    missing = required - set(df.columns)
    if missing:
        print(f"FAIL rule-0 (schema): missing columns {sorted(missing)}")
        return 1

    # Rule 1: the trap column must never be the unit-type source
    if TRAP_COL in df.columns:
        desc_units = df[TRAP_COL].nunique()
        real_units = df[UNIT_COL].nunique()
        if desc_units < real_units:
            report.append(
                f"rule-1 trap confirmed: '{TRAP_COL}' has {desc_units} value(s) for "
                f"{real_units} real unit types -> unit type MUST come from '{UNIT_COL}'")

    # Rule 2: OriginalValue numeric and > 0
    val = pd.to_numeric(df["OriginalValue"], errors="coerce")
    n_nonnum = int(val.isna().sum())
    n_nonpos = int((val <= 0).fillna(False).sum())
    df = df[val.notna() & (val > 0)].copy()
    df["OriginalValue"] = pd.to_numeric(df["OriginalValue"])
    report.append(f"rule-2 non-numeric values dropped: {n_nonnum}")
    report.append(f"rule-2 zero/negative values dropped: {n_nonpos}")

    # Rule 3: no duplicate community x year x unit cells (ambiguous average)
    dups = df.duplicated(subset=KEY_COLS, keep=False)
    n_dup = int(dups.sum())
    if n_dup:
        sample = df.loc[dups, KEY_COLS].head(3).to_dict("records")
        print(f"FAIL rule-3: {n_dup} duplicate community-year-unit rows, e.g. {sample}")
        violations += 1
    else:
        report.append("rule-3 duplicate cells: 0")

    # Rule 4: gaps are gaps — report, never fill
    gaps = 0
    for (csd, u), g in df.groupby(["CSD", UNIT_COL]):
        yrs = sorted(g["Period"].unique())
        if len(yrs) > 1:
            gaps += (yrs[-1] - yrs[0] + 1) - len(yrs)
    report.append(f"rule-4 gap years across all series (show as gaps, NEVER interpolate): {gaps}")

    # Rule 6: short histories -> trend cannot be computed
    hist = df.groupby(["CSD", UNIT_COL])["Period"].nunique()
    short = hist[hist < MIN_TREND_YEARS]
    report.append(f"rule-6 series with <{MIN_TREND_YEARS} years "
                  f"('trend cannot be computed'): {len(short)}")

    # Rule 5: like-for-like N for a provincial figure
    if unit is not None and year is not None:
        cell = df[(df[UNIT_COL] == unit) & (df["Period"] == year)]
        if not len(cell):
            print(f"FAIL rule-5: no rows for unit='{unit}', year={year} — "
                  f"state the gap, do not substitute another unit/year.")
            violations += 1
        else:
            report.append(f"rule-5 provincial N for {unit}, {year}: "
                          f"n = {cell['CSD'].nunique()} communities "
                          f"(median ${cell['OriginalValue'].median():,.0f}, nominal)")

    # --- HARD GATE CHECK: nothing invalid may survive ---
    vfinal = pd.to_numeric(df["OriginalValue"], errors="coerce")
    if vfinal.isna().any() or (vfinal <= 0).any():
        print("FAIL rule-2: invalid OriginalValue survived cleaning")
        violations += 1

    print("=== rent-data-guard report ===")
    print(f"input rows:  {n0}")
    for line in report:
        print(f"  - {line}")
    print(f"VALID rows kept: {len(df)}")

    if clean_out and violations == 0:
        df.to_csv(clean_out, index=False)
        print(f"validated rows written to: {clean_out}")

    if violations:
        print(f"RESULT: FAIL ({violations} rule violation(s)) - DO NOT compute metrics.")
        return 1
    print("RESULT: PASS - safe to compute metrics on the kept rows.")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--unit", default=None)
    ap.add_argument("--year", type=int, default=None)
    ap.add_argument("--clean", dest="clean_out", default=None)
    args = ap.parse_args()
    sys.exit(validate(args.csv, args.unit, args.year, args.clean_out))
