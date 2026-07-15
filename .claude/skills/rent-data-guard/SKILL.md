---
name: rent-data-guard
description: >
  Hard gate for the Alberta Rent Watch monitor. Use BEFORE computing ANY rent level,
  rent growth, trend, or provincial baseline from the Alberta Regional Dashboard /
  CMHC snapshot (Dataset/download.csv). Enforces the project's fixed rules: unit type
  comes from `Rental Unit Type` (NEVER `IndicatorSummaryDescription`, which reads
  "(2-bedroom units)" on every row), values must be numeric and positive, no duplicate
  community-year-unit cells, missing years are gaps (never interpolated), provincial
  figures must carry their N, and a community with fewer than 5 reported years gets
  "trend cannot be computed", not a direction. Trigger whenever the agent is about to
  average, compare, or trend a rent figure. The rule lives here, not in the builder's head.
---

# rent-data-guard (HARD GATE)

This skill is a **hard gate**: it stops the run if the data going into a metric has
not been validated to the project's fixed standard (CLAUDE.md §5). It mirrors the
fire project's `incident-data-guard` — a rule enforced in code, not hoped for.

## When to use
Run `validate.py` on the snapshot or any slice **before** it feeds a level, a
year-over-year change, a trend, or a provincial median. If it exits non-zero, fix
the input — do not compute.

## The fixed rules it enforces (from CLAUDE.md §2/§5 and Knowledge/data-cautions.md)

1. **Unit type comes from `Rental Unit Type` only.** `IndicatorSummaryDescription`
   says "(2-bedroom units)" on **every** row, including 1-bedroom rows — it is a trap
   column. The guard verifies the trap is real and refuses any slice keyed on it.

2. **`OriginalValue` is a nominal annual MEAN rent for purpose-built apartments.**
   The guard drops non-numeric and <= 0 values and fails if any survive. (The
   claim-side labelling — "nominal", "purpose-built", never "market rent" — is
   enforced by the separate `claim-guard` skill.)

3. **One cell = one community x year x unit type.** Duplicate cells make an average
   ambiguous -> hard FAIL.

4. **Missing years are survey gaps, never interpolated.** The guard reports each
   community's gap years in the slice so the caller can show gaps as gaps.

5. **Every provincial figure states its N.** With `--unit` and `--year`, the guard
   prints the exact N (number of communities reporting) to attach to that figure.

6. **Short histories can't carry a trend.** Communities with < 5 reported years (per
   unit type) are listed as `trend cannot be computed` — asserting a direction for
   them is a spec violation.

## How to run
```
python validate.py <path-to-csv>                          # validate the snapshot/slice
python validate.py <path-to-csv> --unit "2 - bedroom" --year 2025   # like-for-like N
python validate.py <path-to-csv> --clean out.csv          # also write validated rows
```
Exit `0` = clean and safe to compute. Exit `1` = a rule was violated; the message
names which rule. **A non-zero exit means do not compute the metric.**

## What "good" looks like (behavior check)
- A duplicated Red Deer 2025 2-bedroom row -> **FAIL rule-3**.
- A rent of `0` or `-100` or `n/a` -> dropped; if one survives -> **FAIL rule-2**.
- The snapshot passes, printing per-unit-type Ns (2025: 2-bedroom n=81, Bachelor n=42),
  gap counts, and the short-history community list.
