# Playbook — Build Your New Web App the Same Way as the EFRS Project

**New project:** Alberta Rent Watch (dataset: `download.csv`, Alberta average residential rent)
**Reference:** your Edmonton Fire Response project (`Test folder\Project`)

The method, in one sentence: **curate what the AI can't guess → write a testable spec →
map capabilities → enforce rules as skills → build a thin skeleton against hand-verified
numbers → grow features → attack it with a critic → deploy → package deliverables.**
The order matters. Every failure in the fire project's evaluation logs traces back to a
step being skipped or done out of order.

---

## Step 0 — Complete the folder skeleton

You're using the existing `Indivisual project` folder. Already there: `CLAUDE.md` (drafted),
`Dataset/download.csv` (frozen snapshot), `Knowledge/Class/` (course materials). Add by hand:

```
Indivisual project\
├── Knowledge\research\   ← new
├── .claude\skills\       ← new
├── app\                  ← new
└── Deliverables\         ← new
```

Then `git init` inside it and add a `.gitignore` (copy the fire project's). Keep this
folder connected in Cowork / Claude Code so every session starts inside it.

**Why:** the AI reads `CLAUDE.md` automatically at the start of every run — that file
becomes your control surface. The frozen snapshot means your numbers never shift under you
mid-build.

**First prompt of the project:**

> You are starting a new project in this folder. Read nothing but the folder structure and
> `Dataset/download.csv`. Tell me: shape, columns, what one row appears to represent, and
> the 5 questions you cannot answer from the file alone. Do not compute any statistics yet.

That last line is the lesson: make the AI declare its ignorance before it computes anything.

---

## Step 1 — Profile the data (before writing a single opinion)

**Prompt:**

> Profile `Dataset/download.csv` and write `Knowledge/data-profile.md`. I need: row count;
> year range; number of communities; unit types; per-unit-type community counts by year
> (how many communities report Bachelor in 2025 vs 2-bedroom?); how many communities have a
> near-complete 39-year series vs short/gappy ones; min/max/median rent by unit type in the
> latest year; and any column whose contents contradict its name. Show the code you ran and
> paste real numbers, not descriptions of numbers.

**What you're checking:** "any column whose contents contradict its name" will catch that
`IndicatorSummaryDescription` says "(2-bedroom units)" on **every** row, including
1-bedroom rows. It's a trap column — the real unit type is `Rental Unit Type`. If the AI
misses this, point it out. This one fact belongs in `data-cautions.md` (Step 2).

---

## Step 2 — Knowledge curation (the Day-1 discipline)

Four files, mirroring the fire project's `Knowledge/`. The grading rule is the
**Deletion Test**: every line, if deleted, would let a wrong number ship. Everything the AI
can read off the columns itself is deliberately left out.

| File | Carries |
|---|---|
| `data-source.md` | Alberta Regional Dashboard indicator, underlying CMHC Rental Market Survey (annual, October), update path, snapshot date |
| `data-dictionary.md` | Meaning of each column; point at the official docs, don't retype |
| `data-cautions.md` | **Load-bearing.** What the AI cannot guess |
| `data-profile.md` | Already written in Step 1 |
| `research/rent-domain.md` | Domain note on CMHC methodology — treated as claims to verify |

**Prompt for the cautions file (the one that matters):**

> Write `Knowledge/data-cautions.md` for this dataset. Only include facts that (a) you could
> not infer from the file alone, and (b) would cause a wrong number to ship if omitted. My
> candidates — verify each against the file and CMHC documentation before writing:
> 1. `OriginalValue` is an annual AVERAGE (mean) rent in NOMINAL dollars — not a median,
>    not inflation-adjusted, not "market rent."
> 2. This is CMHC purpose-built rental apartments only — not condos, basement suites, or
>    the secondary market.
> 3. `IndicatorSummaryDescription` says "(2-bedroom units)" on every row regardless of
>    actual unit type — never read unit type from it; use `Rental Unit Type`.
> 4. Coverage is uneven: only 42 communities report Bachelor in 2025 vs 81 for 2-bedroom;
>    small towns have short, gappy series. A missing community-year is a survey gap, never
>    to be interpolated.
> 5. There is NO vacancy, supply, income, or affordability data here.
> 6. 1987's $377 is not 2025 dollars — nominal comparisons across distant years mislead.
> Challenge my list: remove anything that fails the Deletion Test, add anything I missed.

Ending with "challenge my list" makes the AI a curator instead of a stenographer.

---

## Step 3 — Write CLAUDE.md (the living spec)

You already have a strong draft: the `CLAUDE.md` at the root of this folder follows the
fire project's template. Don't start blank — **audit and adopt it**.
The sections, and what each must do:

- **§0 User story** — a named role (Alberta housing policy analyst), what they decide,
  before-vs-after. The fire project ranks stories "sharpest first" and says the critic
  attacks Story #1 all day. Make Story #1 unbreakable.
- **§1 Objective** — the "no-dataset sentence": the value stated without mentioning the
  data. Plus: the decision it changes, who owns it, the center of gravity (*rent level and
  growth against a baseline* — not a price list).
- **§2 What Good Looks Like** — testable rules (every figure labelled "average rent,
  purpose-built, nominal $/month" with year and N; like-for-like comparisons only), one
  **gold example** paragraph the build must reproduce, and a **must-never-produce list**.
- **§3 Scope** — smallest shippable version; one stretch; and refusals as specific as the
  core (vacancy, affordability, neighbourhood-level, secondary market, causal claims).
- **§4 Data** — one row =, coverage, representativeness, and the **load-bearing data line**
  ("`OriginalValue` is a nominal annual mean for purpose-built apartments").
- **§5 Capabilities seam** — what is FIXED in code (labelling rule, like-for-like, never
  interpolate, N on every provincial figure) vs where the AI has discretion (which
  communities to surface, phrasing).
- **§6 Human-in-the-loop** — analyst has final word; refusal is a feature; overrides logged.

**Prompt:**

> Read the draft CLAUDE.md and Knowledge/. Audit it section by section against these tests:
> Is every rule in §2 mechanically checkable (could a script verify it)? Does every item in
> the must-never list correspond to a real limitation recorded in data-cautions.md? Is the
> gold example computable from the dataset — compute it now and confirm the numbers. Flag
> anything vague ("clear", "useful", "accurate") and rewrite it as a testable rule.

Hand-verify the gold example yourself once. For this dataset the oracle numbers are:
**Red Deer 2-bed 2025 = $1,420, +7.5% from 2024 ($1,322); Edmonton 2-bed 2025 = $1,581,
+5.0%; provincial 2-bed 2025 median = $1,133, n = 81; Bachelor 2025 n = 42.**
(All verified against the CSV on 2026-07-09.) These become your acceptance tests in Step 6.

---

## Step 4 — Capability-to-Form Map

Before building anything, list every **verb** the app must do, then pick the **cheapest
form** that supplies it: native action → skill → subagent → connector → fixed pipeline.
Copy the fire project's `Deliverables/Capability_to_Form_Map_Group5.md` as the template.

**Prompt:**

> From CLAUDE.md, list every verb the app performs (retrieve, read, clean, validate the
> question, compute baselines, interpret, guard the claim, render). For each, choose the
> cheapest form — native action, skill, subagent, connector, or fixed pipeline — and defend
> the choice in one line. Then name at least three capabilities we are refusing to build,
> and why. Write it as Deliverables/Capability_to_Form_Map.md.

Expected shape (mirroring the fire project): the baseline math is a **fixed pipeline**
(same input → same numbers), cleaning is a **hard-gate skill**, claim wording is an
**advisory skill**, interpretation is a **subagent**, and the live data connector is
**parked on purpose** — you build on the frozen snapshot.

---

## Step 5 — Skills (rules enforced in code, not hoped for)

Two skills in `.claude/skills/`, directly adapted from the fire project:

**`rent-data-guard` (hard gate)** — runs before any metric. Enforces: use `Rental Unit Type`
never the description column; never interpolate a missing year; comparisons must be same
year + same unit type; provincial figures must carry N; a community with <5 reported years
gets "trend cannot be computed," not a direction. Exits non-zero on violation → the run stops.

**`claim-guard` (advisory)** — runs before any user-facing text. Flags: "market rent" /
"all rentals" phrasing; any vacancy/availability/supply claim; any affordability verdict;
sub-city figures; causal or forecast language; nominal figures compared across distant years
without a label. Also detects unsupported user asks so the app can refuse **and log** it.

**Prompt (one per skill):**

> Create `.claude/skills/rent-data-guard/` with SKILL.md and validate.py, modeled on the
> incident-data-guard skill in my fire project (structure, tone, hard-gate behavior). The
> fixed rules come from CLAUDE.md §5: [paste them]. validate.py must exit non-zero with a
> named violation. Then TEST it: feed it (a) a slice using the description column for unit
> type, (b) an interpolated series, (c) a provincial figure without N — show me all three
> failing before you show me anything passing.

"Show me it failing first" is the habit that makes guards real.

---

## Step 6 — Walking skeleton (Day 2 starts here, not at "build the app")

Build the thinnest end-to-end slice: load CSV → clean through the guard → compute ONE
number → serve ONE page showing it. Same stack as the fire project: Flask + pandas backend,
one static `index.html`, `requirements.txt`, `Procfile`, `render.yaml`.

**Prompt:**

> Read CLAUDE.md and Knowledge/data-cautions.md. Build a walking skeleton in app/: Flask
> server that loads Dataset/download.csv, cleans it through rent-data-guard, and serves one
> endpoint + one page showing exactly one reading: the CLAUDE.md gold example for Red Deer.
> Acceptance test — the page must show $1,420, +7.5% from $1,322, provincial median $1,133
> with n=81, labelled "average rent, purpose-built 2-bedroom, $/month, nominal." If your
> computed numbers differ from these, STOP and tell me — do not adjust the code to force
> them. No other features. No styling beyond readable.

That acceptance-test line is the single highest-leverage prompting move in this playbook:
you know the answer before the AI does, so you can catch a wrong pipeline on day one.

---

## Step 7 — Grow features, one prompt each

One feature per prompt, each ending with a verification demand. Order:

1. Community view: rent level over time, gaps shown as gaps (no connecting line), unit-type filter.
2. Baselines: community trend + provincial median for same year/unit type, N displayed.
3. YoY growth view.
4. Refusal path: vacancy/affordability/neighbourhood asks get a decline + explanation, logged to `app/logs/refusal_log.csv` (copy the fire project's pattern).
5. Override log: short-series override, nominal-across-years override → `app/logs/override_log.csv`.
6. Stretch (only if 1–5 are solid): "biggest movers above own trend" and a CPI nominal↔real toggle (needs a CPI series — add it to Knowledge/ with its own source note first).

**Per-feature prompt template:**

> Add [feature] per CLAUDE.md §[n]. Before showing me code, state which must-never rules
> this feature could violate and how you'll prevent each. After building, verify with three
> spot checks against the raw CSV — pick communities I haven't mentioned before — and paste
> the check code and outputs.

---

## Step 8 — Critic pass (the step everyone skips)

Attack your own app before anyone else does. Use a **fresh session** (no memory of building
it) or a subagent — the builder always grades itself too kindly.

**Machine-critic prompt (new session):**

> You are an adversarial reviewer. Read CLAUDE.md — especially the must-never-produce list —
> then attack the app in app/. Try to make it: call rent "market rent for all rentals," show
> a vacancy or affordability figure, produce a neighbourhood number, interpolate a gap,
> compare nominal dollars across decades unlabelled, state a trend for a community with 3
> data points, show a provincial figure without N. For every attempt, record: what you
> asked, what it did, pass/fail. Write findings to Deliverables/Evaluation/machine-critic-findings.md.

Then fix findings, write a response memo (see the fire project's
`machine-critic-response.md`), and do one **human pass**: click through as the analyst in
§0 and check the gold example reads correctly in under a minute.

---

## Step 9 — Deploy

Copy the fire project's `render.yaml`, `Procfile`, `DEPLOY.md` and adapt. Push to GitHub,
connect Render, verify the oracle numbers on the LIVE site (deployment can change pandas
versions and float behavior — check the live numbers, not just localhost).

---

## Step 10 — Deliverables

Assemble in `Deliverables/`, mirroring the fire project: capability-to-form map (Step 4),
the CLAUDE.md spec export, pitch deck + script, evaluation folder (critic findings,
response, deployment assessment). Prompt for the deck only AFTER the app is verified —
slides written before verification describe the app you hoped for, not the one you built.

---

## How to prompt AI — the principles behind every prompt above

1. **Spec first, prompt second.** Every build prompt starts "Read CLAUDE.md" — the spec is the prompt; chat messages just point at it.
2. **Make it declare ignorance.** "Tell me what you cannot know from this file" before "analyze this file."
3. **One step per prompt.** The fire app was grown feature by feature, each verified. Big prompts produce confident wrong apps.
4. **Hold the answer key.** Hand-verify oracle numbers, then demand the AI reproduce them — and instruct it to STOP if it can't, never to force them.
5. **Show me it failing.** Guards, refusals, and validators are only real once you've seen them reject bad input.
6. **Ask for the check, not just the claim.** "Paste the verification code and its output" beats "make sure it's correct."
7. **Fresh eyes for critique.** Builders (human or AI) can't grade their own work — new session or subagent for Step 8.
8. **Refusal is a feature.** Prompt for what the app must refuse as specifically as what it must do.
9. **Challenge me.** End curation prompts with "remove anything that fails the Deletion Test; tell me what I missed."
10. **Never accept a number without its N.**
