---
name: presentation-render
description: >
  Deterministic render skill for Alberta Rent Watch. Use whenever the app needs to
  write a KPI caption, chart summary, headline, or the one-paragraph reading for a
  community/unit-type/year slice. Given already-computed figures (rent, prior-year
  rent, YoY %, provincial median, N), it stages the written claim in a FIXED order
  and guarantees the required labels every time: "average rent, purpose-built
  [unit type], $/month, nominal", the year, the N on every provincial figure, a
  "trend cannot be computed" line for series under 5 years, and the fixed scope note
  (CMHC purpose-built, not condos/secondary market, not an affordability measure).
  Same input -> same output. It writes; it makes no analytical judgment.
---

# presentation-render (DETERMINISTIC)

A repeatable procedure with **no judgment in it**: same input produces the same
output every run. It does not decide what the numbers mean — the interpreter supplies
the one-line reading; this skill guarantees the *form* of every user-facing claim so
the spec's labelling rules can never be forgotten in a caption.

## When to use
Before showing any KPI, chart caption, or generated brief. Feed it figures computed
from rows that passed `rent-data-guard`; it returns the standardized block. Then lint
that block with `claim-guard` before it ships.

## Fixed output order (CLAUDE.md sec.2 gold example)
1. **Headline** — `{community} — {unit type}, {year}.`
2. **Level + change** — `Average rent ${rent}, {+/-x.x}% from {prior year} (${prior})`
   (change omitted when the prior year is a gap — say so instead).
3. **Baseline** — `above/below the provincial {unit type} median of ${prov}`
   `(n = {N} communities)`.
4. **Reading** — the one-line pace reading passed in (e.g. "Rent is rising faster
   here than the provincial pace."), or `Trend cannot be computed (fewer than 5
   reported years).` when the history is too short.
5. **Fixed note** — `Note: figures are CMHC purpose-built apartment rent, nominal $,
   annual survey — not condos or the secondary market, and not an affordability
   measure.`

## Guarantees enforced in code (`render.py`)
- The words **"purpose-built"** and **"nominal"** always appear.
- **Every provincial figure carries its `n = X communities`.**
- The forbidden phrases ("market rent", vacancy, affordability verdicts) never appear.
- **`--history-years < 5` replaces the reading** with "trend cannot be computed".
- A missing prior year is stated as a survey gap, never bridged.

## How to run
```
python render.py --community "Red Deer" --unit "2-bedroom" --year 2025 \
  --rent 1420 --prior-year 2024 --prior-rent 1322 --yoy 7.5 \
  --prov-median 1133 --n 81 --history-years 39 \
  --reading "Rent is rising faster here than the provincial pace."
```
Prints the standardized brief block. Exit 0 on success; exit 1 if a required label
could not be produced (a guarantee failed).

## What "good" looks like (behavior check)
Feeding the gold-example numbers reproduces CLAUDE.md sec.2's centerpiece paragraph,
and the output passes `claim-guard` with zero flags.
