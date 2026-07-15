---
name: claim-guard
description: >
  Advisory guardrail for Alberta Rent Watch. Use whenever the app is about to SHOW or
  WRITE a rent figure, label, headline, KPI caption, tooltip, or insight to the user.
  Flags the spec's forbidden claims: calling CMHC purpose-built rent a "market rent
  for all rentals"; any vacancy/availability/supply claim; any affordability or
  rent-to-income verdict; sub-city/neighbourhood figures; causal or certain-forecast
  language; nominal dollars compared across distant years without a nominal/real
  label; and a provincial figure with no N. Also detects when a user request asks for
  something the dataset cannot support (vacancy, affordability, neighbourhood rent,
  condo/secondary market) so the app can refuse and LOG the refusal.
  It advises; the writer rewrites.
---

# claim-guard (ADVISORY)

This skill is **advisory**: it does not block the run, it flags problems in draft
user-facing text and lets a human decide. Its job is to stop the claims CLAUDE.md §2
forbids from ever shipping.

## When to use
- Before rendering any KPI, chart caption, headline, tooltip, or generated insight.
- When a user asks a question, to detect an **unsupported ask** (vacancy,
  affordability, neighbourhood-level, secondary-market rent) that the app must
  refuse and log.

## What it flags (CLAUDE.md sec.2 "must-never-produce" + sec.3/sec.6)
1. **"Market rent" framing** — this is CMHC purpose-built apartment rent only, not
   condos, basement suites, or the whole rental market. Correct label:
   **"average rent, purpose-built [unit type], $/month, nominal."**
2. **Vacancy / availability / supply** — not in this data.
3. **Affordability verdicts** — rent-to-income needs an income dataset we don't have.
4. **Sub-city / neighbourhood figures** — municipality granularity only.
5. **Causal / certain-forecast language** — "caused," "because of," "will rise."
   This is monitoring, not inference.
6. **Unlabelled cross-era nominal comparison** — two years >= 10 apart compared
   without the words nominal/real/inflation/CPI nearby.
7. **Provincial figure without its N** — "provincial median" must carry
   "n = X communities."

## How to run
```
python check_claim.py "<draft text>"          # lint a string
python check_claim.py --file draft.txt       # lint a file
echo "<text>" | python check_claim.py -      # lint stdin
```
Exit `0` = no flags. Exit `2` = at least one flag (advisory — the writer rewrites,
the human may still proceed).

## Refusal logging (sec.6: refusal is a feature)
When the input is a user request for an unsupported metric, the skill emits a
`REFUSAL` line. Append it to `refusal_log.csv` (timestamp, request, reason).
Overrides of defaults (short-series trend shown anyway, nominal across distant
years) go to `override_log.csv` with the stated reason.

## What "good" looks like (behavior check)
- "Calgary's market rent for all rentals is $1,800" -> FLAG rule-1.
- "Vacancy is tightening in Red Deer" -> FLAG rule-2 + REFUSAL.
- "Rent is unaffordable in Canmore" -> FLAG rule-3.
- The CLAUDE.md gold example (Red Deer 2025 paragraph) -> PASS, zero flags.
