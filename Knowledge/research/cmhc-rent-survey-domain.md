# Domain Note — CMHC Rental Market Survey (claims to verify, not facts)

*Distilled context the agent can't read off the columns. Each claim is marked with how it was
(or should be) verified before the app leans on it.*

1. **What CMHC surveys:** privately initiated, purpose-built rental structures (apartment
   buildings with ≥3 rental units, in centres CMHC covers), surveyed each **October**.
   → Verify against CMHC's methodology page before quoting in the app. **[verify: CMHC
   methodology, cmhc-schl.gc.ca]**

2. **What it excludes:** condos rented out by owners, secondary suites/basement suites,
   single-family rentals, short-term rentals. This is why the spec forbids "market rent for
   all rentals" — in cities with large secondary markets the purpose-built average can differ
   materially from what a new renter pays. **[verify: CMHC definitions]**

3. **Averages are of OCCUPIED and vacant units' asking structure per CMHC's method** — the
   published community "average rent" reflects the surveyed universe in that October, so
   year-over-year moves can reflect stock composition changes (new buildings entering, old
   ones leaving), not just price changes on the same units. CMHC publishes a separate
   "same-sample" rent-change estimate for that reason. **[verify: CMHC RMS tables]**

4. **Publication cadence:** survey in October, national release usually the following
   winter; the Alberta Regional Dashboard republishes after that. So "2025" in this file =
   October 2025 conditions. **[verify: dashboard indicator page]**

5. **Why small communities blink in and out:** CMHC suppresses cells with insufficient
   sample or reliability — the gaps in this file are suppressions/non-surveys, which is why
   they must never be interpolated. **[verify: CMHC data-quality codes a/b/c/d]**

*None of these claims may appear in the app as fact until verified against the primary
source; until then they shape defaults (gaps as gaps, purpose-built labelling), not copy.*
