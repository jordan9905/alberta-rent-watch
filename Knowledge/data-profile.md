# Data Profile

*A profiled snapshot of the actual file, so the agent and the analyst know what one row is and
how representative the data is. Figures computed from `../Dataset/download.csv` on 2026-07-09
with pandas; reproducible. Round in the dashboard; these are the source figures.*

## Shape & coverage
- **6,169 rows × 7 columns.** One row = one community × year × unit type = average monthly rent
  for that cell. **0 duplicate cells, 0 missing values, 0 non-numeric values.**
- **Years:** 1987 → 2025, annual (CMHC Rental Market Survey, each October).
- **90 communities** (`CSD`), each with a unique `CSDUID`. Note the literal name
  `Lloydminster (Part)` — the Alberta side of a bi-provincial city.
- **4 unit types** (`Rental Unit Type`): 2-bedroom (1,755 rows), 1-bedroom (1,696),
  3-bedroom (1,627), Bachelor (1,091).
- **No provincial aggregate rows exist** — any provincial median must be computed from the
  reporting communities, and must carry that year's N.

## ⚠ The trap column
`IndicatorSummaryDescription` contains exactly **one value for all 6,169 rows** —
"Average Residential Rent (2-bedroom units)" — including on 1-bedroom, 3-bedroom, and
Bachelor rows. **Unit type must be read from `Rental Unit Type`, never from this column.**

## Coverage is uneven — the N behind any provincial figure moves by year and unit type
Communities reporting, by year:

| Year | Bachelor | 1-bed | 2-bed | 3-bed |
| :--- | ---: | ---: | ---: | ---: |
| 1987 | 9 | 10 | 10 | 9 |
| 1995 | 11 | 11 | 11 | 11 |
| 2005 | 46 | 70 | 71 | 63 |
| 2015 | 52 | 83 | 84 | 72 |
| 2024 | 43 | 78 | 84 | 71 |
| 2025 | **42** | 75 | **81** | 71 |

The survey expanded from ~10 cities (1987–1990s) to 70–90 communities (mid-2000s on). A
"provincial" figure for 1987 describes 10 large cities, not Alberta — never pool across eras.

## Series completeness (2-bedroom, the widest series)
- Only **10 of 90** communities have a near-complete 39-year series: Calgary, Camrose,
  Edmonton, Grande Prairie, Lethbridge, Lloydminster (Part), Medicine Hat, Red Deer,
  Wetaskiwin, Wood Buffalo.
- Median community reports **19 of 39** years; **149 gap-years** inside 2-bedroom series
  (survey didn't report — show as gaps, never interpolate).
- Across all 327 community×unit series: **640 gap-years** and **20 series with < 5 reported
  years** (trend cannot be computed for these).

## Rent levels, 2025 (nominal $/month, purpose-built)
| Unit type | n | min | median | max |
| :--- | ---: | ---: | ---: | ---: |
| Bachelor | 42 | 578 | 881 | 1,440 |
| 1-bedroom | 75 | 625 | 969 | 1,880 |
| 2-bedroom | 81 | 710 | **1,133** | 2,446 |
| 3-bedroom | 71 | 750 | 1,360 | 3,676 |

Value range across the whole file: $207 (early years, nominal) → $3,676. 1987 dollars are not
2025 dollars — label everything nominal or show a CPI-adjusted view.

## Provincial 2-bedroom median, recent years (computed, with N)
| Year | Median | n |
| :--- | ---: | ---: |
| 2021 | $922 | 80 |
| 2022 | $927 | 81 |
| 2023 | $990 | 82 |
| 2024 | $1,091 | 84 |
| 2025 | $1,133 | 81 |

Provincial pace 2024→2025: **+3.9%** (median-to-median; N changed 84→81 — state both Ns).

## Movement snapshot (2-bedroom, 2025 vs 2024, communities reporting both years)
- **Fastest risers:** Hinton +24.0%, Okotoks +21.7%, Crowsnest Pass +18.7%, Nanton +18.4%,
  Pincher Creek +16.7%.
- **Fallers exist too:** Greenview No. 16 −44.3%, Claresholm −20.9%, Smoky Lake −14.5% —
  small-town cells are volatile (small building stock behind a mean), so single-year swings
  in small communities deserve a caution, not a headline.
- Oracle anchors (verified by hand): **Red Deer $1,420 (+7.5%)**, **Edmonton $1,581 (+5.0%)**,
  both above the provincial +3.9% pace.

## Quality flags for the build
1. Trap column (above) — enforced by `rent-data-guard` rule-1.
2. Gaps are survey non-reports, not zeros — 640 gap-years; render as gaps.
3. N varies year to year even for the same unit type (81 in 2025 vs 84 in 2024) — YoY
   comparisons of the *provincial median* mix community sets; say so.
4. Bachelor coverage is half of 2-bedroom coverage (42 vs 81 in 2025) — provincial Bachelor
   figures are thin; always show N.
5. Values are annual **means** of purpose-built apartment rents — sensitive to stock changes
   in small communities (see Greenview −44.3%).
