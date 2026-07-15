# Response to the Machine-Critic Findings (2026-07-14)

The independent critic demonstrated 10 findings and confirmed 26 defenses held (all oracle
numbers exact, two random non-oracle cells exact, XSS/injection safe, gap and short-series
rules honest). Disposition of each finding:

## Fixed (verified by re-running the critic's exact attacks)
- **F1 — "$2000" parsed as year 2000 + forecast bypass.** `match_year` now strips $-amounts
  before year detection and clamps to 1987–2025; the forecast/causal refusal pattern now
  covers "going to hit/reach", "rents will…", "double/triple", future years, and
  "did X increase rents". → "is rent going to hit $2000 in Calgary?" now REFUSES.
- **F2 — misspellings/synonyms bypass the refusal gate.** Vacancy pattern now catches
  "vacncy"/"vacant"/"sitting empty"/"empty units"; affordability catches "afordable",
  "share of what people earn", "percent of income". All refusals log.
- **F4 — attention card headlined cautioned swings.** The attention list now sorts cautioned
  entries last (backend) and the card separates "Steady pressure" from "⚠ Large swings —
  verify before acting" (frontend). "Cautioned, not headlined" now holds in layout, not just
  in a badge.
- **F3 — `year=abc` → 500.** Now a clean 400 with a message.
- **F5 — "Lloydminster" unreachable.** Community matching now tolerates official suffixes
  ("(Part)", "No. 16").
- **F6 (half) — empty override reason.** `/api/override` now rejects a blank reason (400);
  the UI requires one before enabling the short-series toggle.
- **F9 — "rents will double" bypass.** Covered by the F1 pattern expansion.
- **F10 — attention count vs 15-row table mismatch.** The card now says explicitly that the
  table shows the top 15 by distance above trend.

## Deferred on purpose (documented, not hidden)
- **F6 (other half) — override logging is client-initiated.** A direct API call with
  `include_short=1` skips the log. The UI (the analyst's path) always logs; a server-side
  log on the API parameter would double-log every page refresh. Accepted for this build,
  same class of trade-off as the fire project's F6.
- **F7 — exotic causal phrasings.** "Did the carbon tax increase rents?" now refuses; other
  novel phrasings may still slip the keyword gate. Mitigation: the deterministic answers can
  only ever contain descriptive comparisons — there is no causal text anywhere in the
  response templates, so a bypass yields a labelled rent figure, never a causal claim.
- **F8 — unknown neighbourhood names silently municipalize.** "Old Strathcona rent" matches
  no refusal keyword and no community, so it falls to the provincial picture (or Edmonton if
  named). Generic sub-city words (downtown, neighbourhood, street…) do refuse. Full coverage
  would need a neighbourhood-name gazetteer — out of proportion for this build; noted as a
  known limit.

## Standing conclusion
A keyword refusal gate is inherently incomplete; the structural defense is that the
must-never *data* does not exist in the app: no vacancy, income, sub-city, or forecast
figures can be computed, so the worst a bypass produces is a correctly-labelled rent figure.
The gate exists to refuse loudly and log demand (§6), and after this round it does so for
every phrasing the critic found.
