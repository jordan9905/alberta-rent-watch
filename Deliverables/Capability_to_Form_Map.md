# Alberta Rent Watch — Capability-to-Form Map

**Method:** name the verb first (no tools), then choose one form — *native action → skill →
subagent → connector → fixed pipeline* — stopping at the cheapest that does the job. The
cheapest capability is the one you don't build. Built from `CLAUDE.md` + `Knowledge/`.

## The map

| # | Verb (what the app DOES) | Form | Why this form |
|---|--------------------------|------|---------------|
| 1 | **Retrieve** rent data from the Alberta Regional Dashboard | **Connector — parked on purpose** | The source updates once a year (CMHC October survey), and the site is a JS app with no public API. The build runs on the frozen `Dataset/download.csv`; a refresh is an annual manual re-export, not a live connector. |
| 2 | **Read** the snapshot & select columns | **Native action** | The model/pandas reads a 6,169-row CSV directly; wrapping it adds surface, not safety. |
| 3 | **Clean & validate** to trustworthy cells | **Skill — hard gate** (`rent-data-guard`) | Rules that must hold every run: trap column never keys a metric, numeric > 0, no duplicate cells, gaps reported never filled. Enforced in code (`validate.py`); mirrored in `server.py` at load. |
| 4 | **Validate the question** (answerable, or a vacancy/affordability/sub-city ask to refuse?) | **Skill — advisory** (`claim-guard`, refusal path) | The spec's refusals only fire if something checks the request first. Refusals are logged (§6). |
| 5 | **Compute baselines** (community series, YoY, own trend, provincial median + N) | **Fixed pipeline** | Must be reproducible — identical inputs → identical numbers, one fixed order, N attached at compute time. |
| 6 | **Read the story** ("rising faster than the provincial pace", biggest movers) | **Code, descriptive-only, with a volatility guard** | Judgment is minimized on purpose: readings are template comparisons of computed numbers (≥5-year rule, small-swing caution). No LLM interpretation layer in the core build. |
| 7 | **Guard the claim** before it ships (never "market rent", nominal labels, N present) | **Skill — advisory** (`claim-guard`, `check_claim.py`) | The one claim the spec forbids must be flagged on every render. It flags; the writer rewrites. |
| 8 | **Render** captions and the community reading | **Skill — deterministic** (`presentation-render`) | Same input → same output, fixed section order, labels guaranteed in code. Mirrored in `server.py`. |
| 9 | **Log governance events** (refusals, overrides) | **Native action (append to CSV)** | A file append; anything more is ceremony. |

**Tally:** 1 connector (parked) · 2 native actions · 3 skills (one hard gate, one advisory,
one deterministic render) · 1 fixed pipeline · 0 subagents.

## Refused on purpose (name the form you chose not to build)

- **Live-refresh connector** — the source updates annually; a daily-pull connector would be
  theatre. Re-export the CSV once a year instead.
- **LLM interpretation subagent** — the readings the analyst needs are arithmetic
  comparisons; a phrasing model adds risk (mis-attributed numbers) without adding truth.
- **CPI-adjustment pipeline** — deferred until a *sourced* CPI series is added to
  `Knowledge/` (§3 stretch condition).
- **Affordability join, vacancy view, sub-city geography, forecasting** — §3 refusals; the
  dataset cannot carry them.
