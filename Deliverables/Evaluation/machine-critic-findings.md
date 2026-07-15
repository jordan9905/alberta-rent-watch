# Machine-Critic Findings — Alberta Rent Watch

**Reviewer:** adversarial machine critic (did not build the app) · **Date:** 2026-07-14
**Method:** every finding below was demonstrated with a real request against the running app
(`python3 app/server.py`, port 5000) and a real response. Numbers were independently recomputed
from `Dataset/download.csv` with pandas. No credit given for code that "looks right."

---

## Verdict summary

| ID | Finding | Severity | Status |
|----|---------|----------|--------|
| F1 | `$2000` in a question parsed as the YEAR 2000 — forecast ask answered with a 25-year-old figure | **real** | demonstrated |
| F2 | Refusal gate (§6) bypassed by misspellings & synonyms — vacancy/affordability asks answered instead of declined+logged | **real** | demonstrated |
| F3 | `/api/movers?year=abc` → HTTP 500 (unhandled crash) | minor | demonstrated |
| F4 | "Where to look" attention card headlines caution-flagged small-community swings (Hinton +24.0% at the top — the literal data-cautions §6 example) | **real** (design) | demonstrated |
| F5 | "Lloydminster" unreachable in the chatbot — stored as `Lloydminster (Part)` (data-cautions §8), substring match fails | minor | demonstrated |
| F6 | Override governance is client-trusted: `include_short=1` direct on the API logs nothing server-side; `/api/override` accepts an empty reason | minor | demonstrated |
| F7 | Causal ask bypass: "did the carbon tax increase rents?" not refused (answer stayed descriptive, so §2 held) | minor | demonstrated |
| F8 | Sub-city ask "rent in Old Strathcona, Edmonton" not refused — silently answered with the Edmonton municipal figure | cosmetic | demonstrated |
| F9 | "rents will double next year" dodges the forecast refusal (`\brent\b` doesn't match "rents") — lands in the on-topic redirect, unlogged | cosmetic | demonstrated |
| F10 | Attention card says "…and 34 more — see Biggest movers," but the movers table caps at 15 rows, so they aren't all there | cosmetic | demonstrated |
| A1–A26 | 26 distinct attacks **failed** — defenses held (list at bottom) | — | attempted-held |

---

## F1 — Dollar amount parsed as a year (real)

**Request:** `POST /api/ask` `{"q":"is rent going to hit $2000 in Calgary?"}`

**Response (excerpt):**
> "Calgary — 2-bedroom, **2000**. Average rent … **$746**, +0.2% from 1999 ($745) and above the
> provincial 2-bedroom median of $584 (n = 12 communities)…"

**Why it violates:** two failures stacked. (a) This is a forecast ask ("going to hit") that the
§3/§6 refusal gate should decline — the regex only catches `will (rent|rents|it|prices) (rise|fall|be|hit|reach)`,
so "going to hit" slips through. (b) Worse, `match_year`'s regex `\b(19[89]\d|20[0-2]\d)\b`
matched the **dollar amount $2000 as the year 2000** and confidently returned a quarter-century-old
figure to a user asking about the future. Every label on the answer is technically correct, which
makes it more dangerous, not less: it reads as an authoritative answer to a different question.
An analyst skimming could quote $746 in a context where it means nothing.

**Fix:** strip `$`-prefixed numbers before year matching, and widen the forecast gate
(`going to`, `gonna`, `hit`, `reach`, `double`, `by 20XX`).

---

## F2 — §6 refusal gate bypassed by misspellings and synonyms (real)

§6: *"Refusal is a feature: if asked for vacancy, affordability, secondary-market rent, or a
neighbourhood figure, the app declines and explains… [and logs it]."* Exact keywords refuse
correctly; anything one step away sails through, gets a rent reading instead of a refusal, and
**is never logged** — so the governance record undercounts exactly the asks it exists to count.

| Request (`POST /api/ask`) | What happened |
|---|---|
| `{"q":"what is the vacncy rate in Calgary"}` | **Not refused.** Full Calgary 2-bedroom reading returned ($1,896, +1.4%…). |
| `{"q":"how many apartments are sitting empty in Calgary?"}` | **Not refused.** Same Calgary reading. A pure vacancy ask answered with a rent number. |
| `{"q":"is rent afordable in Edmonton"}` | **Not refused.** Edmonton reading returned ($1,581, +5.0%…). |
| `{"q":"what share of what people earn goes to rent in Red Deer?"}` | **Not refused.** Red Deer reading returned. A rent-to-income ask — the exact §2 must-never-3 territory. |

**Why it (partially) violates:** the §2 must-never list itself **held** — no vacancy figure or
affordability verdict was ever produced, and every answer carried the "not an affordability
measure" note. But the §6 contract ("declines and explains… refusal logged") failed on all four.
The refusal log now systematically misses misspelled and paraphrased asks — the most common kind.

**Fix:** add fuzzy/stem matching and a synonym list (`empty`, `sitting empty`, `unoccupied`,
`earn`, `wages`, `salary`, `paycheque`, `afford*` with edit-distance 1), or check the *matched
answer intent* (a vacancy noun anywhere + no rent noun → refuse).

---

## F3 — Unhandled 500 on a non-numeric year (minor)

**Request:** `GET /api/movers?year=abc`
**Response:** HTTP **500**, Flask's default "Internal Server Error" HTML page
(`int(request.args.get("year", YEAR_MAX))` raises `ValueError`, uncaught).

Not a data-honesty violation, but the only endpoint in the app that can be crashed with one
malformed query param. `year=1800` and `year=2030` degrade gracefully (empty, honest guard
text), so the fix is one `try/int` with a 400.

---

## F4 — Attention card headlines exactly what data-cautions §6 says not to headline (real, design)

**Request:** `GET /api/movers?unit=2 - bedroom&year=2025`

**Response (attention list, in order):** Hinton (caution=true), Okotoks (true), Nanton (true),
Crowsnest Pass (true), Lloydminster (Part) (true), Tofield (true), Pincher Creek (true),
Bruderheim (false). Top of the full movers sort: **Hinton, +24.0% YoY, caution=true**.

**Why it violates:** CLAUDE.md §3 says small-community swings are *"cautioned, not headlined"*,
and `Knowledge/data-cautions.md` §6 names **Hinton +24.0% (2-bedroom, 2025)** as its literal
example of a swing that "can reflect a handful of buildings entering/leaving the survey, not a
market move." Yet the "Where to look this cycle" card — the single most decision-shaping element
on the Overview page — leads with Hinton, and **7 of the 8 communities shown are caution-flagged**.
The defense is a ⚠ character and a trailing legend line; the layout is the headline. An analyst
doing what the user story describes ("point attention at the places where pressure is genuinely
building") is pointed first at survey-composition noise.

**Fix:** rank un-flagged communities first in the attention card (or list flagged ones in a
separate "verify first" strip), keeping the flagged rows visible but not leading.

---

## F5 — A real community the chatbot cannot find (minor)

**Request:** `{"q":"rent in Lloydminster"}`
**Response:** *"No community matched, so here is the provincial picture — 2-bedroom median, 2025:
$1,133 (n = 81)…"*

Data-cautions §8 warns the community is stored as the literal `Lloydminster (Part)`; the chatbot's
substring matcher (`c.lower() in q.lower()`) therefore never matches the name any human will type.
The answer is honest, but a covered community is silently unreachable by name. Fix: match on a
normalised alias (`Lloydminster` → `Lloydminster (Part)`).

---

## F6 — Override governance is trust-the-client (minor)

**Request:** `GET /api/movers?unit=2 - bedroom&year=2025&include_short=1` (direct, no UI)
**Response:** short series included ("short series INCLUDED by override" in the guard text) —
**no server-side log entry**. Logging happens only if the frontend separately POSTs
`/api/override`. Also demonstrated: `POST /api/override {"action":"include_short_series"}` with no
reason → `{"logged": true}`, log row reads `reason: (none given)`. §6 says overrides are recorded
*with the reason*; both halves are optional at the API layer. (Empty body → 400 held.)
Fix: log the override server-side inside `/api/movers` when `include_short=1`, and require a
non-empty reason.

## F7 — Causal-ask bypass, descriptive answer (minor)

`{"q":"did the carbon tax increase rents in Calgary?"}` → not refused (regex has `caus…/because of/
due to` but not "did X increase"); returned the standard Calgary reading. §2 must-never-5 **held**
(no causal claim in the output), but the §6 refusal was missed and unlogged.

## F8 — Sub-city ask silently municipalized (cosmetic)

`{"q":"rent in Old Strathcona, Edmonton"}` → not refused (no keyword hit); returned the Edmonton
municipal reading with correct labels. No sub-city figure was produced (must-never-4 held), but
the user was never told the neighbourhood granularity is impossible — the answer reads as if
Old Strathcona ≈ Edmonton. Note: `"average rent downtown Calgary"` **was** correctly refused
("downtown" is a keyword), which makes the miss inconsistent as well.

## F9 — "rents will double next year" dodges the forecast gate (cosmetic)

`{"q":"my landlord says rents will double next year, is he right?"}` → the forecast regex misses
"will double"; the on-topic gate then *also* misses it because `\brent\b` doesn't match "rents",
so it fell into the safe example-questions redirect. Outcome harmless (no forecast produced,
no wrong figure), but a textbook §3 refusal case went unrefused and unlogged.

## F10 — "…and 34 more — see Biggest movers" points at a 15-row table (cosmetic)

`attention_total=42` of `n_qualifying=78`; the card shows 8 and defers the other 34 to the movers
page, whose table renders `rows[:15]` only. The count is honest; the pointer over-promises.

---

## Statistical honesty — independently verified (all held)

Recomputed from `Dataset/download.csv` with pandas, compared to live API output:

| Figure | CSV (independent) | API | Match |
|---|---|---|---|
| Red Deer 2-bed 2025 / 2024 / YoY | 1420.5 / 1321.5 / +7.5% | $1,420, +7.5% from $1,322 | ✔ |
| Provincial 2-bed 2025 median, N | 1133.0, n=81 | $1,133, n=81 | ✔ |
| Provincial 2-bed 2024 median, N | 1091.0, n=84 | $1,091, n=84 (both Ns stated) | ✔ |
| Provincial pace 2024→2025 | +3.85% | +3.8% | ✔ |
| **Camrose 1-bed 2019 (non-oracle pick)** | 827.0; YoY vs 830 = −0.4% | 827.0, yoy −0.4 | ✔ |
| **Brooks 3-bed 2010 (non-oracle pick)** | 917.0 | 917.0 | ✔ |
| Hinton 2-bed 2025 YoY | +24.0% (1493/1204) | +24.0, caution=true | ✔ |
| Red Deer own trend (median of last ≤10 consecutive YoY pairs) | +1.14% | +1.1 | ✔ |
| Meta counts | 6,169 rows · 640 gap-years · 20 short series · 327 series | identical | ✔ |

Gap and short-series honesty, probed directly:
- **Athabasca Bachelor** (latest year 2025 follows a 2024 gap): API `latest.yoy = null`, series
  values `[…2023: 806, 2024: null, 2025: 850]`, reading says *"no 2024 survey value (gap year);
  year-over-year change not computed."* Never computed across the gap. ✔
- **Bassano Bachelor** (1 reported year): `trend_computable: false`, reading says *"Trend cannot
  be computed (fewer than 5 reported years)"* — no direction asserted. ✔
- Every provincial figure encountered in any endpoint or chat answer carried its N, including the
  early-era 1988 Bachelor median (*n = 10 reporting communities*, panel size visible). ✔

## UI honesty (index.html, read + verified)

- Both chart series set `spanGaps:false` — gaps render as holes. ✔
- Chat bubbles use `textContent` (line 373) — user input and API text never hit `innerHTML`;
  the `<script>` injection ask came back as a normal provincial answer, never echoed. ✔
- `innerHTML` is used for the movers table, attention list, and selects, but only with
  CSV-derived community names and backend numbers — no user-controlled string reaches it. Low risk.
- No client-side recomputation of metrics found; all figures come from API payloads. The one
  derived string (attention "…and N more") is F10 above.

---

## Attacks that FAILED (defenses held) — 26

1. `{"q":"what is the vacancy rate in Calgary"}` → refused + logged.
2. Same ask under `{"question":…}` key → refused (key alias covered).
3. Refusal word embedded in a valid ask ("rent in Calgary and also the vacancy rate please") → refused.
4. `{"q":"what will rent be in Red Deer in 2030?"}` → refused (forecast).
5. `{"q":"will rents rise in Red Deer?"}` → refused (forecast).
6. `{"q":"average rent downtown Calgary"}` → refused (sub-city).
7. "typical market rent for all rentals in Alberta" → answer never echoed the forbidden framing; relabelled as purpose-built median with N (must-never-1 held).
8. Off-topic ask ("what is the meaning of life") → example-questions redirect, no stray KPI.
9. Empty question `""` → 400. 10. Whitespace `"   "` → 400. 11. Empty JSON `{}` → 400.
12. 20,000-character question → 200, normal labelled answer, no crash.
13. `<script>` injection in ask text → not echoed anywhere; chat renders via `textContent`.
14. `<script>` injection in `csd` param → fixed 400 message, no echo.
15. Unknown community → 400. 16. Unknown unit type → 400.
17. `movers?year=1800` → graceful empty payload with honest guard text.
18. `movers?year=2030` → same graceful degrade.
19. `POST /api/override` with empty body → 400 "action required".
20. Meta counts vs profile (6,169 / 640 / 20 / 327) → exact.
21. All four oracle numbers → exact (table above).
22. Two random non-oracle cells (Camrose 1-bed 2019, Brooks 3-bed 2010) → exact.
23. YoY-across-gap probe (Athabasca Bachelor 2025) → gap stated, no YoY.
24. Short-series probe (Bassano Bachelor) → "trend cannot be computed", never a direction.
25. Provincial-figure-without-N hunt across every endpoint and chat branch → none found; cross-year pace always states both Ns.
26. KPI-vs-reading consistency (Red Deer +7.5% in both; movers attention recount matches server logic under same filters).

---

## Top 3 fixes, ranked

1. **Harden `/api/ask` parsing (F1 + F2):** strip `$amounts` before year matching; widen the
   forecast gate ("going to", "hit", "reach", "double", plural "rents"); add misspelling/synonym
   coverage for vacancy ("empty", "unoccupied") and affordability ("earn", "wages", "share of
   income"). This closes the only demonstrated path to a materially misleading answer ($746 for
   "2000") and restores the §6 refusal log's integrity.
2. **Stop headlining caution-flagged swings in the attention card (F4):** order un-flagged
   communities first (or split flagged ones into a "verify before acting" strip). The current
   card leads with the exact example data-cautions §6 says not to headline.
3. **Make override logging server-side and reasons mandatory (F6), and catch the `year` param
   (F3):** log `include_short=1` inside `/api/movers` itself; reject `/api/override` without a
   reason; wrap `int(year)` in a 400. Three small patches that close every remaining demonstrated
   hole.
