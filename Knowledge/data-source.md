# Data Source

*Connect the source so the agent reads it in full — do not paste a fragment.*

## Primary source — Average Residential Rent (Alberta Regional Dashboard)

- **Publisher:** Government of Alberta — Alberta Regional Dashboard
  (https://regionaldashboard.alberta.ca, "Explore an Indicator" → *Average Residential Rent*).
- **Underlying data:** **CMHC Rental Market Survey** — annual survey of purpose-built rental
  apartment structures, conducted each **October**; results published by CMHC the following
  winter. The dashboard republishes CMHC's community-level averages.
- **Update frequency:** annual (one new survey year per release). ⚠ The exact refresh date on
  the dashboard is unconfirmed — the site is a JavaScript app that blocks simple fetching;
  confirm on the indicator page before promising "live" anything. There is no daily API here;
  unlike the fire project, a refresh connector is at most a once-a-year pull.
- **License / terms:** Government of Alberta open information; CMHC data subject to CMHC
  terms. Cite both.

### Local copy (frozen snapshot)
- `../Dataset/download.csv` — 6,169 rows × 7 columns, exported from the Regional Dashboard.
- Coverage: 90 Alberta communities (`CSD`), 1987 → 2025, 4 unit types.
- This snapshot is the build's single source of truth; the app runs from it.

### Related sources (NOT in this file — needed only for stretch goals)
- **CPI (Alberta), Statistics Canada** — required before any nominal↔real toggle ships.
- **CMHC Housing Market Information Portal** (cmhc-schl.gc.ca) — the primary publication of
  the same survey, useful for cross-checking a suspicious cell.
- **Income data (StatCan)** — would be required for any affordability measure; deliberately
  out of scope (CLAUDE.md §3).

## What one row is
One **community × year × unit type** cell: the average monthly rent (nominal $) for
purpose-built rental apartments of that unit type, in that community, that October.
