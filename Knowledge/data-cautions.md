# Data Cautions — What the Agent Cannot Guess

*The Deletion Test: every line below, if removed, would let a wrong number ship. Things the
agent can read off the data for itself are deliberately not here. Read this before computing
anything.*

## 1. `OriginalValue` is a nominal annual MEAN rent for purpose-built apartments. (The load-bearing line.)
It is the average monthly rent from the **CMHC Rental Market Survey** — purpose-built rental
apartment buildings only, surveyed each October. It is **not** a median, **not**
inflation-adjusted, **not** the whole rental market, and **not** an affordability measure.
- ✅ Honest framing: "average rent, purpose-built [unit type], $/month, nominal."
- ❌ Forbidden framing: "market rent," "typical rent for all rentals," "what renters pay,"
  or any rent-to-income/affordability verdict.
- If someone needs condo/secondary-market rent, vacancy, or affordability, **this dataset
  cannot answer it** — say so and stop.

## 2. `IndicatorSummaryDescription` is a trap column — never read unit type from it.
It says **"Average Residential Rent (2-bedroom units)" on all 6,169 rows**, including
1-bedroom, 3-bedroom, and Bachelor rows. The real unit type is in `Rental Unit Type`.
Key on the wrong column and every non-2-bedroom figure ships mislabelled.

## 3. Missing community-years are survey gaps, never zeros and never to be filled.
640 gap-years sit inside the 327 community×unit series (149 in 2-bedroom alone). CMHC simply
didn't publish those cells (small sample, no survey). Show a gap in the line; **never
interpolate** across it, and never treat absence as $0 or as "no rental stock."

## 4. The N behind any provincial figure moves every year — state it, every time.
Coverage grew from ~10 cities (1987–1990s) to 70–90 communities (mid-2000s on), and still
wobbles year to year (2-bedroom: n=84 in 2024, n=81 in 2025; Bachelor: only 42 in 2025).
Two consequences the agent will otherwise miss:
- A "provincial median" for 1987 describes **10 large cities**, not Alberta. Never pool or
  compare across eras as if the panel were constant.
- Even adjacent years mix slightly different community sets — a provincial YoY pace compares
  n=84 against n=81. State both Ns.

## 5. Nominal dollars across distant years mislead. 1987's $377 is not 2025 money.
Every figure is nominal. Any comparison across ~10+ years must either say "nominal $"
explicitly or show a CPI-adjusted (real) view. There is no CPI series in this file — adding
one is a separate, sourced join.

## 6. Small-community cells are volatile — a mean over a tiny building stock.
Single-year swings like Greenview No. 16 −44.3% or Hinton +24.0% (2-bedroom, 2025) can
reflect a handful of buildings entering/leaving the survey, not a market move. Any "biggest
movers" reading needs a minimum-history rule (≥5 reported years for a trend; 20 series fail
this) and should caution on small communities rather than headline them.

## 7. There are no provincial rows, no vacancy, no income, no sub-city geography.
Every row is one municipality (`CSD`). Provincial figures must be **computed** (median across
reporting communities, with N). The file contains nothing about vacancy/availability/supply,
incomes, or neighbourhoods — asks for these are refusals, logged, per CLAUDE.md §6.

## 8. One naming quirk: `Lloydminster (Part)`.
The Alberta side of a bi-provincial city. Keep the literal string when joining or filtering;
don't "clean" it to Lloydminster and silently create a mismatch.
