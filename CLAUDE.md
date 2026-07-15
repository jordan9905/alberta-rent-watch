# CLAUDE.md — Living Spec

**Project:** Alberta Rent Watch — Community Rent Pressure Monitor
**Read this file at the start of every run.**

Knowledge backing this spec lives in `Knowledge/` — read `data-cautions.md` before computing
anything (it is load-bearing: every line, if ignored, lets a wrong number ship).

---

## 0. User story (who this is for — read before §1)

**Role:** an **Alberta housing / affordable-housing policy analyst** who advises where provincial
or municipal housing attention should go, and has to defend that call in a review.

**What they're doing:** Each planning cycle the analyst needs to know **which Alberta communities
are seeing rent climb fastest and pull above their own historical trend and the provincial norm**,
by unit type — so they can point attention at the places where affordability pressure is genuinely
building, not where it merely feels expensive. Before this monitor they would eyeball CMHC tables
one city at a time with no baseline in front of them. Now they open the dashboard, read a city's
latest average rent against its own trend and against the provincial median for the same year and
unit type — N attached — and can say "Red Deer's 2-bedroom rent is up 7.5% this year, well above
the provincial pace" as a traceable number rather than an impression.

---

## 1. Objective

**No-dataset sentence:** *This lets an Alberta housing analyst see where rents are climbing fastest
and drifting above the norm, across 90 communities and 39 years by unit type, so they can direct
affordable-housing attention where pressure is building — a comparison they cannot make by hand.*

- **Decision it changes:** where housing attention, monitoring, or follow-up review is directed,
  based on which communities and unit types show rent rising abnormally against the norm.
- **User who owns it:** an Alberta housing / affordable-housing policy analyst who can act on it.
- **Leverage:** the data is public and spans 39 years and 90 communities; the value is turning a
  wide, flat table into a normed, decidable picture of where rent pressure is concentrating.
- **Center of gravity:** *rent level and rent growth against a baseline* — not a single chart, not
  a raw price list.

## 2. What Good Looks Like (make it testable)

- **Every rent figure is labelled** "average rent, purpose-built [unit type], $/month, nominal,"
  with its **year** and the **number of communities (N)** behind any provincial figure.
- **Comparisons are like-for-like:** a community's latest year is compared against **its own trend**
  and against the **provincial median for the same year and the same unit type** — never against a
  different unit type or a pooled multi-year figure.
- **Nominal vs real is explicit.** Either show an inflation-adjusted (real $) view or label every
  figure nominal — 1987's $377 is not 2025 dollars. Never compare across distant years without
  saying which.
- **Missing data is stated, never filled.** A community/year with no survey value shows a gap, not
  an interpolated line. Any provincial figure states how many communities reported that year.
- **The N moves between years — say so.** A provincial pace across years compares slightly
  different community sets (2-bedroom: n=84 in 2024 vs n=81 in 2025); any cross-year provincial
  comparison states both Ns.
- **When a community has too short a history** to define a trend (fewer than 5 reported years),
  the app says the trend can't be computed rather than asserting a direction.

**Gold example (the centerpiece the build should reproduce):**
> *"Red Deer — 2-bedroom, 2025. Average rent $1,420, up 7.5% from 2024 ($1,322) and above the
> provincial 2-bedroom median of $1,133 (n = 81 communities). Rent is rising faster here than the
> provincial pace. Note: figures are CMHC purpose-built apartment rent, nominal $, annual survey —
> not condos or the secondary market, and not an affordability measure."*

**Must-never-produce list:**
1. Any figure called "market rent for all rentals" — this is CMHC **primary/purpose-built** rent only.
2. Any **vacancy, availability, or supply** claim — not in this data.
3. Any **affordability** verdict (rent-to-income) without a separate income dataset joined in.
4. A **sub-city / neighbourhood** figure — the data is municipality-level only.
5. A **causal** claim ("policy X raised rents") or a forecast presented as certainty.
6. A nominal figure compared to a distant year as if the dollars were equivalent.

## 3. Scope

- **Smallest valuable version (must ship):** filterable views of (a) **rent level** and
  (b) **rent growth (year-over-year and vs the community's own trend)** by community, unit type, and
  year, each shown against a baseline (the community's history and the provincial norm for the same
  year + unit type).
- **One stretch (only if the core is solid):** a "biggest movers" reading that flags the communities
  rising fastest above their own trend this year — with a volatility guard: only series with ≥5
  reported years qualify, and small-community swings (a mean over a handful of buildings; e.g.
  Greenview No. 16 −44.3% in 2025) are cautioned, not headlined. And a nominal ↔ real
  (CPI-adjusted) toggle — only after a sourced CPI series is added to `Knowledge/`.
- **Out of scope — refused, as specifically as the core:**
  - **Vacancy / availability / supply** — not measured here.
  - **Affordability (rent-to-income)** — needs an income source not in this dataset.
  - **Neighbourhood / address-level rent** — municipality granularity only.
  - **Secondary-market / condo / basement-suite rent** — CMHC covers purpose-built apartments.
  - **Causal or predictive claims** — this is monitoring, not inference.

## 4. Data

- **Source:** Government of Alberta — **Alberta Regional Dashboard**, indicator *Average Residential
  Rent*; underlying data is the **CMHC Rental Market Survey** (annual, October). Frozen snapshot in
  `Dataset/download.csv`. Confirm the live/annual update path in `Knowledge/data-source.md`.
- **One row =** one community × year × unit type = the average monthly rent for that cell.
  6,169 rows; no blank cells row-wise, but **640 gap-years** sit inside the 327 community×unit
  series (years CMHC didn't publish) — a gap is absent, not zero, and never interpolated.
- **Trap column:** `IndicatorSummaryDescription` reads "(2-bedroom units)" on **every** row,
  whatever the actual unit type. Unit type comes from `Rental Unit Type` only.
- **Coverage:** 90 Alberta communities, 1987 → 2025 (annual), 4 unit types (Bachelor, 1/2/3-bedroom).
- **Representativeness:** CMHC surveys **purpose-built rental apartments** only. Coverage is uneven —
  only ~10 communities have a near-complete 39-year 2-bedroom series; Bachelor units are reported by
  far fewer communities (42 in 2025). Small towns have short or gappy series.
- **The load-bearing data line:** `OriginalValue` is an **annual average (mean) rent in nominal
  dollars** for purpose-built apartments — not a market-wide rent, not a median, not affordability.

## 5. Capabilities (the seam — agent's discretion vs. fixed behaviour)

- **Fixed (the agent may not vary):**
  - The "purpose-built, nominal $, annual average" labelling rule and the must-never list (§2).
  - Unit type is read from `Rental Unit Type` only — `IndicatorSummaryDescription` is a known
    trap column and must never key a metric.
  - Like-for-like comparison: same year + same unit type; baseline = provincial norm and/or the
    community's own history. Provincial figures are computed (no provincial rows exist).
  - Never interpolate a missing year; state N on every provincial figure; <5 reported years →
    "trend cannot be computed."
- **Agent's discretion:** which communities/comparisons to surface for a question, how to phrase the
  "what changed" reading, choice of baseline window when the user doesn't specify one.

## 6. Human-in-the-Loop (governance)

- The **analyst has the final word**; the app informs, it does not decide.
- **Refusal is a feature:** if asked for vacancy, affordability, secondary-market rent, or a
  neighbourhood figure, the app **declines and explains** the data cannot support it.
- **Override logging:** when a user overrides a default (includes a short-series community, switches
  to nominal across distant years, etc.), record the override and the reason.

---

## Build spec (fill in as you build — Day 2)
> Leave this section to grow as the app takes shape: architecture, endpoints, cleaning rules in
> code. Mirror the three skills in `.claude/skills/` in code so the honesty rules hold at
> runtime, not just at authoring time.

### Progress record
- **2026-07-09 — Knowledge stocked (Day 1 complete):** `data-profile.md`, `data-cautions.md`
  (8 rules), `data-source.md`, `data-dictionary.md`, `research/cmhc-rent-survey-domain.md`.
- **2026-07-09 — Skills built and behavior-tested** (each shown failing on bad input first):
  - `rent-data-guard` (hard gate): trap column, numeric>0 values, no duplicate cells, gaps
    reported never filled, like-for-like N, <5-year rule. FAILs a corrupted CSV; PASSes the
    snapshot (n=81 for 2-bedroom 2025).
  - `claim-guard` (advisory): market-rent/vacancy/affordability/sub-city/causal/cross-era-
    unlabelled/provincial-without-N + REFUSAL detection. Gold example passes with 0 flags.
  - `presentation-render` (deterministic): reproduces the §2 gold paragraph; output passes
    claim-guard; short history renders "trend cannot be computed."

- **2026-07-09 — Capability-to-form map** written (`Deliverables/Capability_to_Form_Map.md`):
  1 parked connector · 2 native actions · 3 skills · 1 fixed pipeline · 0 subagents; refused
  on purpose: live-refresh connector, LLM interpretation, CPI pipeline (until sourced),
  affordability/vacancy/sub-city/forecasting.
- **2026-07-09 — App built and behavior-verified** (`app/server.py` + `app/static/index.html`):
  - **Backend:** Flask + pandas, loads `Dataset/download.csv` through the rent-data-guard
    rules at import (violation → refuses to serve). Endpoints: `/api/meta` (lists, counts,
    governance tallies), `/api/community?csd&unit` (series with gaps as nulls, per-year
    provincial median + N, YoY only across consecutive reported years, own trend = median of
    last ≤10 YoY pairs, deterministic reading), `/api/movers?unit&year` (≥5-year guard,
    |YoY|≥15% caution flags, provincial pace with both Ns), `/api/ask` POST (refusal gate in
    code first — accepts both `q` and `question` keys — then on-topic gate, then deterministic
    community/provincial/movers answers), `/api/override` POST. Refusals →
    `app/logs/refusal_log.csv`, overrides → `app/logs/override_log.csv`. No LLM layer (see
    capability map).
  - **Frontend:** single white-theme SPA, left sidebar, 4 pages (How to use · Overview ·
    Biggest movers · Ask the data). 5 KPI cards; history chart with `spanGaps:false` (gaps
    render as holes) + provincial-median dashed line with N in tooltip; YoY bar chart; each
    chart has an insight caption; movers table with caution badges; ask page renders refusals
    in amber; governance panel (valid cells, gap-years, short series, refusal/override counts)
    on the guide page; fixed scope note in the footer. Chart.js via CDN only.
  - **Verified 2026-07-09:** all oracle numbers below reproduced via the API; short series
    (Bassano Bachelor, 1 yr) renders "trend cannot be computed"; latest-year-after-gap
    (Athabasca Bachelor 2025) states the gap instead of a YoY; movers excludes Greenview-type
    swings via the guard and flags |YoY|≥15%; all five refusal categories refuse **and log**
    under both JSON keys; off-topic asks are redirected; live API text passes `claim-guard`
    with 0 flags; override logging works.

- **2026-07-14 — Decision-layer upgrade (user review round 1):** (1) "Where to look this
  cycle" attention card on Overview — communities above BOTH their own trend and the
  provincial pace (`/api/movers` now returns `attention`/`attention_total`); (2) movers table
  gained a "vs prov. median" column separating catching-up-from-cheap vs overheating-from-high
  (e.g. Nanton +18.4% YoY but −3.5% vs median, Okotoks +21.7% and +57.6%); (3) cross-unit-type
  strip on Overview (caught Red Deer 1-bed at +13.6% while 2-bed shows +7.5%); (4) copy button
  on the reading paragraph; (5) include-short-series toggle on Movers wired to `/api/override`
  with a reason prompt — §6 override logging now reachable from the UI. Guide notes the
  red-means-rising convention. Oracles re-verified exact; claim-guard still passes API text.

- **2026-07-14 — Independent machine-critic pass (Step 8):** a separate adversarial agent
  demonstrated 10 findings (26 attacks held, incl. all oracles + 2 random cells + XSS).
  8 fixed and re-verified (year-vs-$ parsing, misspelled/synonym refusal bypasses, attention
  card no longer headlines cautioned swings, 400 on bad params, Lloydminster matching,
  mandatory override reason, "rents will double", count-vs-table text); 2 deferred with
  reasons (client-initiated override logging, neighbourhood-name gazetteer). See
  `Deliverables/Evaluation/machine-critic-findings.md` + `machine-critic-response.md`.

### Verify before shipping (oracle numbers — hand-verified against the CSV, 2026-07-09)
- Red Deer 2-bed 2025 = **$1,420, +7.5%** from 2024 ($1,322).
- Edmonton 2-bed 2025 = **$1,581, +5.0%**.
- Provincial 2-bed 2025 median = **$1,133, n = 81** (2024: $1,091, n = 84 — state both Ns).
- Provincial 2-bed pace 2024→2025 = **+3.8%** (median-to-median 1091→1133 = +3.85%, rounds
  to +3.8 at one decimal; mixed panel — corrected 2026-07-09 during build verification).
- Bachelor 2025 n = **42**. Gap-years across all series = **640**; series <5 years = **20**.
- A no-baseline check: a community with <5 reported years must render "trend cannot be
  computed," never a direction.
