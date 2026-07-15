# Data Dictionary (curated)

*Distilled column meanings for `../Dataset/download.csv`. One row = one **community × year ×
unit type** cell (0 duplicates, 0 missing values in the file).*

| Column | Meaning | Notes for use |
| :--- | :--- | :--- |
| `CSDUID` | Statistics Canada Census Subdivision unique ID (e.g. 4808011 = Red Deer). | Stable join key if boundaries/other StatCan data are ever added. 90 unique. |
| `CSD` | Community (Census Subdivision) name. | 90 unique; matches CSDUID 1:1. Keep `Lloydminster (Part)` literal. |
| `Period` | Survey year, 1987–2025. | One CMHC October survey per year. Missing years for a community are gaps — see cautions #3. |
| `IndicatorSummaryDescription` | Indicator label. | ⚠ **Trap column** — reads "(2-bedroom units)" on every row regardless of actual unit type. Never use for unit type. See cautions #2. |
| `Rental Unit Type` | The REAL unit type: `Bachelor`, `1 - bedroom`, `2 - bedroom`, `3 - bedroom`. | Note the exact strings (spaces around the hyphen). The only valid unit-type source. |
| `UnitOfMeasure` | `$` on every row. | Nominal Canadian dollars per month. |
| `OriginalValue` | **Average (mean) monthly rent, nominal $, purpose-built rental apartments** of that unit type, that community, that October. | The load-bearing column — see cautions #1. Range in file: $207–$3,676. |

## Derived values the app computes (not in the file)
- **Provincial median** for a year + unit type = median of `OriginalValue` across reporting
  communities — always carries its N (cautions #4).
- **YoY growth** = community's value vs its own prior surveyed year (never across a gap).
- **Own-trend baseline** = the community's history for the same unit type; requires ≥5
  reported years, else "trend cannot be computed."
