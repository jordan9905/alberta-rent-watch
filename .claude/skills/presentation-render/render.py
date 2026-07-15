#!/usr/bin/env python3
"""
presentation-render / render.py  (DETERMINISTIC)

Stages Alberta Rent Watch's written claim in a FIXED order and guarantees the
spec's required labels (CLAUDE.md sec.2). Same input -> same output. No analytical
judgment: the interpreter supplies the reading; this formats it.

Exit 0 = block produced with all guarantees. Exit 1 = a guarantee failed.

Example:
    python render.py --community "Red Deer" --unit "2-bedroom" --year 2025 \
      --rent 1420 --prior-year 2024 --prior-rent 1322 --yoy 7.5 \
      --prov-median 1133 --n 81 --history-years 39 \
      --reading "Rent is rising faster here than the provincial pace."
"""
import sys
import argparse

MIN_TREND_YEARS = 5

FIXED_NOTE = ("Note: figures are CMHC purpose-built apartment rent, nominal $, "
              "annual survey — not condos or the secondary market, and not an "
              "affordability measure.")


def build_block(a):
    lines = []
    # 1. Headline
    lines.append(f"{a.community} — {a.unit}, {a.year}.")

    # 2. Level + change (a missing prior year is a gap, never bridged)
    level = f"Average rent (purpose-built {a.unit}, $/month, nominal) ${a.rent:,.0f}"
    if a.prior_rent is not None and a.yoy is not None:
        level += f", {a.yoy:+.1f}% from {a.prior_year} (${a.prior_rent:,.0f})"
    else:
        level += f" — no {a.prior_year} survey value (gap year); change not computed"
    # 3. Baseline with N
    if a.prov_median is not None:
        rel = "above" if a.rent > a.prov_median else "below"
        level += (f" and {rel} the provincial {a.unit} median of "
                  f"${a.prov_median:,.0f} (n = {a.n} communities).")
    else:
        level += "."
    lines.append(level)

    # 4. Reading — or the short-history refusal
    if a.history_years is not None and a.history_years < MIN_TREND_YEARS:
        lines.append(f"Trend cannot be computed (fewer than {MIN_TREND_YEARS} "
                     f"reported years for this community/unit type).")
    elif a.reading:
        lines.append(a.reading)

    # 5. Fixed scope note
    lines.append(FIXED_NOTE)
    return "\n".join(lines)


def check_guarantees(block, a):
    failures = []
    low = block.lower()
    if "purpose-built" not in low:
        failures.append("missing required 'purpose-built' label")
    if "nominal" not in low:
        failures.append("missing required 'nominal' label")
    if a.prov_median is not None and "n = " not in block:
        failures.append("provincial figure missing its N")
    for bad in ("market rent", "vacancy", "affordable", "affordability"):
        # the fixed note's denial ("not an affordability measure") is allowed
        if bad in low.replace("not an affordability measure", ""):
            failures.append(f"forbidden phrase '{bad}' present")
    if (a.history_years is not None and a.history_years < MIN_TREND_YEARS
            and "cannot be computed" not in low):
        failures.append("short history not labelled 'trend cannot be computed'")
    return failures


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--community", required=True)
    ap.add_argument("--unit", required=True)
    ap.add_argument("--year", required=True, type=int)
    ap.add_argument("--rent", required=True, type=float)
    ap.add_argument("--prior-year", dest="prior_year", type=int, default=None)
    ap.add_argument("--prior-rent", dest="prior_rent", type=float, default=None)
    ap.add_argument("--yoy", type=float, default=None)
    ap.add_argument("--prov-median", dest="prov_median", type=float, default=None)
    ap.add_argument("--n", type=int, default=None)
    ap.add_argument("--history-years", dest="history_years", type=int, default=None)
    ap.add_argument("--reading", default=None)
    args = ap.parse_args()

    block = build_block(args)
    failures = check_guarantees(block, args)

    print(block)
    if failures:
        print("\nRENDER GUARANTEE FAILED:")
        for f in failures:
            print(f"  - {f}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
