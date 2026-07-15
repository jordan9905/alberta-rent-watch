#!/usr/bin/env python3
"""
Alberta Rent Watch - backend.

FIXED rules (CLAUDE.md sec.5), mirrored from .claude/skills/:
- rent-data-guard: unit type from `Rental Unit Type` ONLY (IndicatorSummaryDescription is a
  trap column), values numeric > 0, no duplicate community-year-unit cells, gaps are absent
  (never interpolated), every provincial figure carries its N, <5 reported years -> "trend
  cannot be computed".
- claim-guard: refuse + log vacancy / affordability / sub-city / secondary-market /
  causal-forecast asks.
- presentation-render: every figure labelled "average rent, purpose-built [unit type],
  $/month, nominal" with year and N.

Figures are CMHC purpose-built apartment rent, nominal $, annual October survey - not condos
or the secondary market, and not an affordability measure. The analyst owns every decision.
"""
import os
import re
import csv
import datetime

import pandas as pd
from flask import Flask, jsonify, request, send_from_directory

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "..", "Dataset", "download.csv")
LOGS = os.path.join(BASE, "logs")
os.makedirs(LOGS, exist_ok=True)

UNIT_COL = "Rental Unit Type"
MIN_TREND_YEARS = 5
VOLATILE_YOY_PCT = 15.0  # |YoY| above this in a small survey -> caution, not headline

FIXED_NOTE = ("Figures are CMHC purpose-built apartment rent, nominal $, annual October "
              "survey — not condos or the secondary market, and not an affordability measure.")

app = Flask(__name__, static_folder="static")


# ----------------------------------------------------------------------------- data (hard gate)
def load_data():
    """Mirrors rent-data-guard/validate.py. A violation raises - the app must not serve."""
    df = pd.read_csv(DATA)
    required = {"CSD", "Period", UNIT_COL, "OriginalValue"}
    missing = required - set(df.columns)
    if missing:
        raise RuntimeError(f"rent-data-guard rule-0: missing columns {sorted(missing)}")
    val = pd.to_numeric(df["OriginalValue"], errors="coerce")
    df = df[val.notna() & (val > 0)].copy()
    df["OriginalValue"] = pd.to_numeric(df["OriginalValue"])
    df["Period"] = df["Period"].astype(int)
    if df.duplicated(["CSD", "Period", UNIT_COL]).any():
        raise RuntimeError("rent-data-guard rule-3: duplicate community-year-unit cells")
    # NOTE: unit type is NEVER read from IndicatorSummaryDescription (trap column).
    return df


DF = load_data()
UNITS = sorted(DF[UNIT_COL].unique())          # ['1 - bedroom', '2 - bedroom', ...]
COMMUNITIES = sorted(DF["CSD"].unique())
YEAR_MIN, YEAR_MAX = int(DF["Period"].min()), int(DF["Period"].max())

# series history counts (for the <5-year rule)
HIST = DF.groupby(["CSD", UNIT_COL])["Period"].nunique()
GAP_YEARS = 0
for (_c, _u), g in DF.groupby(["CSD", UNIT_COL]):
    yrs = sorted(g["Period"].unique())
    if len(yrs) > 1:
        GAP_YEARS += (yrs[-1] - yrs[0] + 1) - len(yrs)


def unit_label(unit):
    """'2 - bedroom' -> '2-bedroom' for display."""
    return unit.replace(" - ", "-")


def prov_stats(unit, year):
    """Provincial median for one year + unit type, with N. None if no rows (a gap, stated)."""
    cell = DF[(DF[UNIT_COL] == unit) & (DF["Period"] == year)]
    if not len(cell):
        return None
    return {"median": round(float(cell["OriginalValue"].median())),
            "n": int(cell["CSD"].nunique())}


def community_series(csd, unit):
    """{year: value} for reported years only - gaps stay absent."""
    g = DF[(DF["CSD"] == csd) & (DF[UNIT_COL] == unit)]
    return {int(y): float(v) for y, v in zip(g["Period"], g["OriginalValue"])}


def yoy_pairs(series):
    """[(year, pct)] only for consecutive reported years - never across a gap."""
    out = []
    for y in sorted(series):
        if (y - 1) in series:
            out.append((y, (series[y] / series[y - 1] - 1) * 100))
    return out


def own_trend(series):
    """Median YoY over the last up-to-10 consecutive-year pairs. None if <MIN_TREND years."""
    if len(series) < MIN_TREND_YEARS:
        return None
    pairs = yoy_pairs(series)
    if not pairs:
        return None
    recent = [p for _, p in pairs[-10:]]
    return float(pd.Series(recent).median())


def log_row(fname, detail):
    path = os.path.join(LOGS, fname)
    new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["timestamp", "detail"])
        w.writerow([datetime.datetime.now().isoformat(), detail])


def log_count(fname):
    path = os.path.join(LOGS, fname)
    if not os.path.exists(path):
        return 0
    with open(path, encoding="utf-8") as f:
        return max(0, sum(1 for _ in f) - 1)


# ----------------------------------------------------------------------- render (deterministic)
def render_reading(csd, unit, series):
    """Mirrors presentation-render/render.py: fixed order, labels guaranteed."""
    ul = unit_label(unit)
    years = sorted(series)
    y = years[-1]
    rent = series[y]
    lines = [f"{csd} — {ul}, {y}."]

    level = f"Average rent (purpose-built {ul}, $/month, nominal) ${rent:,.0f}"
    if (y - 1) in series:
        prior = series[y - 1]
        yoy = (rent / prior - 1) * 100
        level += f", {yoy:+.1f}% from {y - 1} (${prior:,.0f})"
    else:
        level += f" — no {y - 1} survey value (gap year); year-over-year change not computed"
    prov = prov_stats(unit, y)
    if prov:
        rel = "above" if rent > prov["median"] else "below"
        level += (f" and {rel} the provincial {ul} median of ${prov['median']:,} "
                  f"(n = {prov['n']} communities).")
    else:
        level += "."
    lines.append(level)

    if len(series) < MIN_TREND_YEARS:
        lines.append(f"Trend cannot be computed (fewer than {MIN_TREND_YEARS} reported "
                     f"years for this community and unit type).")
    else:
        trend = own_trend(series)
        prov_now, prov_prior = prov_stats(unit, y), prov_stats(unit, y - 1)
        parts = []
        if (y - 1) in series and trend is not None:
            yoy = (series[y] / series[y - 1] - 1) * 100
            parts.append(f"this year's {yoy:+.1f}% vs its own trend of {trend:+.1f}%/yr "
                         f"(median of recent year-over-year changes)")
        if prov_now and prov_prior:
            pace = (prov_now["median"] / prov_prior["median"] - 1) * 100
            parts.append(f"the provincial {ul} pace of {pace:+.1f}% "
                         f"(medians, n = {prov_prior['n']} → {prov_now['n']} communities)")
        if parts:
            lines.append("Context: " + "; ".join(parts) + ".")
    lines.append("Note: " + FIXED_NOTE)
    return "\n".join(lines)


# ------------------------------------------------------------------------ claim-guard (refusals)
REFUSE = [
    (re.compile(r"\b(vac\w*nc\w*|vacant|availab(le|ility)\s*(rate|units)|housing\s*supply|"
                r"units\s*available|shortage|(sitting|standing|are)\s*empty|"
                r"empty\s*(units|apartments|suites|rentals))\b", re.I),
     "vacancy / availability / supply — this dataset has no vacancy or supply data"),
    (re.compile(r"\b(un)?af+ord[ai]b\w*|rent[-\s]?to[-\s]?income|income|cost[-\s]?burden|"
                r"share\s*of\s*(what\s*people\s*)?(earn|income|pay(cheque)?|wages?)|"
                r"percent(age)?\s*of\s*(income|earnings|wages?)", re.I),
     "affordability — rent-to-income needs an income dataset that is not joined in"),
    (re.compile(r"\b(neighbou?rhood|downtown|suburb|district|postal\s*code|street|address)\b",
                re.I),
     "sub-city geography — the data is municipality-level only"),
    (re.compile(r"\b(condo|basement\s*suite|secondary\s*market|airbnb|single[-\s]family|"
                r"house\s*rent)\b", re.I),
     "secondary-market rent — CMHC surveys purpose-built rental apartments only"),
    (re.compile(r"\b(will\s+(rents?|it|prices?|calgary|edmonton)\b|"
                r"(rents?|prices?)\s+will\b|going\s+to\s+(hit|reach|rise|fall|double|go)|"
                r"(hit|reach)\s+\$\s*\d|double|triple|forecast|predict|"
                r"next\s*year'?s?|in\s*20(2[6-9]|[3-9]\d)\b|"
                r"caus(e|ed|es|ing)|because\s*of|due\s*to|"
                r"(did|does|do|why)\b.{0,50}\b(increase|raise|lower|drive|push)\w*\s+"
                r"(the\s+)?rents?)\b", re.I),
     "forecasts / causal claims — this is monitoring, not inference"),
]

ON_TOPIC = re.compile(r"\b(rent|bedroom|bachelor|median|average|provincial|community|"
                      r"trend|growth|rose|rising|increase|compare|movers?)\b", re.I)


def match_community(q):
    ql = q.lower()
    hits = [c for c in COMMUNITIES if c.lower() in ql]
    if not hits:  # tolerate suffixes like "Lloydminster (Part)" / "Greenview No. 16"
        hits = [c for c in COMMUNITIES
                if re.split(r"\s*(\(|no\.)", c.lower())[0].strip() in ql]
    return max(hits, key=len) if hits else None  # longest match wins


def match_unit(q):
    ql = q.lower()
    if "bachelor" in ql or "studio" in ql:
        return "Bachelor"
    m = re.search(r"([123])\s*[-\s]?\s*(bed(room)?|br)\b", ql)
    if m:
        return f"{m.group(1)} - bedroom"
    return "2 - bedroom"  # default; stated in the answer


def match_year(q):
    q = re.sub(r"\$\s*[\d,]+", " ", q)          # "$2000" is a rent amount, not a year
    m = re.findall(r"\b(19[89]\d|20[0-2]\d)\b", q)
    yrs = [int(y) for y in m if YEAR_MIN <= int(y) <= YEAR_MAX]
    return yrs[-1] if yrs else YEAR_MAX


# ----------------------------------------------------------------------------------- endpoints
@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")


@app.route("/api/meta")
def meta():
    latest_n = {u: prov_stats(u, YEAR_MAX)["n"] for u in UNITS}
    return jsonify({
        "communities": COMMUNITIES,
        "units": UNITS,
        "unit_labels": {u: unit_label(u) for u in UNITS},
        "year_min": YEAR_MIN, "year_max": YEAR_MAX,
        "rows": int(len(DF)),
        "gap_years": int(GAP_YEARS),
        "short_series": int((HIST < MIN_TREND_YEARS).sum()),
        "series_total": int(len(HIST)),
        "latest_n_by_unit": latest_n,
        "refusals_logged": log_count("refusal_log.csv"),
        "overrides_logged": log_count("override_log.csv"),
        "note": FIXED_NOTE,
    })


@app.route("/api/community")
def community():
    csd = request.args.get("csd", "Red Deer")
    unit = request.args.get("unit", "2 - bedroom")
    if csd not in COMMUNITIES or unit not in UNITS:
        return jsonify({"error": "unknown community or unit type"}), 400
    s = community_series(csd, unit)
    if not s:
        return jsonify({"csd": csd, "unit": unit, "empty": True,
                        "message": f"{csd} has no reported {unit_label(unit)} values — "
                                   f"a survey gap, not zero rent.", "note": FIXED_NOTE})
    years = list(range(min(s), max(s) + 1))
    values = [s.get(y) for y in years]                      # None = gap, never interpolated
    prov = [prov_stats(unit, y) for y in years]
    yoy = dict((y, round(p, 1)) for y, p in yoy_pairs(s))
    latest = max(s)
    trend = own_trend(s)
    prov_now, prov_prior = prov_stats(unit, latest), prov_stats(unit, latest - 1)
    pace = None
    if prov_now and prov_prior:
        pace = round((prov_now["median"] / prov_prior["median"] - 1) * 100, 1)
    # cross-unit-type strip: the same community across all 4 unit types
    units_summary = []
    for u in UNITS:
        su = community_series(csd, u)
        if not su:
            units_summary.append({"unit": u, "unit_label": unit_label(u), "none": True})
            continue
        ly = max(su)
        uy = (su[ly] / su[ly - 1] - 1) * 100 if (ly - 1) in su else None
        units_summary.append({"unit": u, "unit_label": unit_label(u), "year": ly,
                              "rent": round(su[ly]),
                              "yoy": None if uy is None else round(uy, 1)})
    return jsonify({
        "csd": csd, "unit": unit, "unit_label": unit_label(unit),
        "units_summary": units_summary,
        "years": years, "values": values,
        "prov_median": [p["median"] if p else None for p in prov],
        "prov_n": [p["n"] if p else None for p in prov],
        "yoy": yoy,
        "latest": {"year": latest, "rent": round(s[latest]),
                   "yoy": yoy.get(latest),
                   "prov": prov_now, "prov_prior": prov_prior, "prov_pace": pace},
        "reported_years": len(s),
        "gap_years": (max(s) - min(s) + 1) - len(s),
        "trend": None if trend is None else round(trend, 1),
        "trend_computable": len(s) >= MIN_TREND_YEARS,
        "reading": render_reading(csd, unit, s),
        "note": FIXED_NOTE,
    })


@app.route("/api/movers")
def movers():
    unit = request.args.get("unit", "2 - bedroom")
    try:
        year = int(request.args.get("year", YEAR_MAX))
    except (TypeError, ValueError):
        return jsonify({"error": "year must be a number"}), 400
    include_short = request.args.get("include_short") == "1"   # override — logged client-side
    if unit not in UNITS:
        return jsonify({"error": "unknown unit type"}), 400
    prov_now, prov_prior = prov_stats(unit, year), prov_stats(unit, year - 1)
    pace = None
    if prov_now and prov_prior:
        pace = round((prov_now["median"] / prov_prior["median"] - 1) * 100, 1)
    rows = []
    for csd in COMMUNITIES:
        s = community_series(csd, unit)
        if year not in s or (year - 1) not in s:
            continue                                        # no YoY across a gap
        short = len(s) < MIN_TREND_YEARS
        if short and not include_short:
            continue                                        # volatility guard: trend rule
        yoy = (s[year] / s[year - 1] - 1) * 100
        trend = None if short else own_trend(s)
        rows.append({
            "csd": csd, "rent": round(s[year]), "prior": round(s[year - 1]),
            "yoy": round(yoy, 1),
            "vs_prov_pct": (None if not prov_now else
                            round((s[year] / prov_now["median"] - 1) * 100, 1)),
            "trend": None if trend is None else round(trend, 1),
            "above_trend_pp": None if trend is None else round(yoy - trend, 1),
            "caution": abs(yoy) >= VOLATILE_YOY_PCT,
            "short": short,
            "reported_years": len(s),
        })
    rows.sort(key=lambda r: (r["above_trend_pp"] is None, -(r["above_trend_pp"] or 0),
                             -r["yoy"]))
    # attention list: above BOTH baselines (own trend and provincial pace).
    # Cautioned swings sort LAST — "cautioned, not headlined" (CLAUDE.md §3).
    attention = [r for r in rows
                 if r["above_trend_pp"] is not None and r["above_trend_pp"] > 0
                 and pace is not None and r["yoy"] > pace]
    attention.sort(key=lambda r: (r["caution"], -(r["above_trend_pp"] or 0)))
    excluded = len([c for c in COMMUNITIES if community_series(c, unit)]) - len(rows)
    return jsonify({
        "unit": unit, "unit_label": unit_label(unit), "year": year,
        "rows": rows[:15],
        "n_qualifying": len(rows), "n_excluded": excluded,
        "include_short": include_short,
        "attention": [{"csd": r["csd"], "yoy": r["yoy"], "vs_prov_pct": r["vs_prov_pct"],
                       "above_trend_pp": r["above_trend_pp"], "caution": r["caution"]}
                      for r in attention[:8]],
        "attention_total": len(attention),
        "guard": (f"Only series with >= {MIN_TREND_YEARS} reported years and a reported "
                  f"{year - 1} value qualify ({excluded} communities excluded"
                  + (", short series INCLUDED by override" if include_short else "")
                  + f"). Swings >= {VOLATILE_YOY_PCT:.0f}% are flagged — a mean over a "
                  f"small building stock can move on survey composition, not market price."),
        "prov": prov_now, "prov_prior": prov_prior, "prov_pace": pace,
        "note": FIXED_NOTE,
    })


@app.route("/api/override", methods=["POST"])
def override():
    d = request.get_json(force=True, silent=True) or {}
    action = str(d.get("action", ""))[:200].strip()
    reason = str(d.get("reason", ""))[:300].strip()
    if not action:
        return jsonify({"error": "action required"}), 400
    if not reason:
        return jsonify({"error": "a reason is required — overrides are logged with why"}), 400
    log_row("override_log.csv", f"{action} | reason: {reason or '(none given)'}")
    return jsonify({"logged": True})


@app.route("/api/ask", methods=["POST"])
def ask():
    d = request.get_json(force=True, silent=True) or {}
    q = str(d.get("q") or d.get("question") or "").strip()
    if not q:
        return jsonify({"error": "empty question"}), 400

    # (1) refusal gate - checked in code before anything answers
    for pat, why in REFUSE:
        if pat.search(q):
            log_row("refusal_log.csv", q)
            return jsonify({"refused": True, "answer":
                f"I can't answer that: {why}. This monitor covers average purpose-built "
                f"apartment rent (nominal $/month) by community, unit type, and year — "
                f"levels, year-over-year growth, and comparisons to the provincial median. "
                f"The refusal has been logged."})

    # (2) on-topic gate
    if not ON_TOPIC.search(q) and not match_community(q):
        return jsonify({"refused": False, "answer":
            "I can answer questions like: “What was Red Deer's 2-bedroom rent in 2025?”, "
            "“How fast is rent rising in Hinton?”, “What's the provincial median for "
            "bachelor units?”, or “Which communities are the biggest movers?”"})

    unit = match_unit(q)
    year = match_year(q)
    ul = unit_label(unit)

    # (3) movers ask
    if re.search(r"\b(movers?|fastest|biggest|rising\s*most|top)\b", q, re.I):
        rows = []
        for csd in COMMUNITIES:
            s = community_series(csd, unit)
            if year in s and (year - 1) in s and len(s) >= MIN_TREND_YEARS:
                rows.append((csd, (s[year] / s[year - 1] - 1) * 100))
        rows.sort(key=lambda r: -r[1])
        top = ", ".join(f"{c} ({p:+.1f}%)" for c, p in rows[:3])
        return jsonify({"refused": False, "answer":
            f"Fastest year-over-year risers, purpose-built {ul}, {year} (nominal $, series "
            f"with >=5 reported years only): {top}. Caution: large swings in small "
            f"communities can reflect survey composition, not market price. {FIXED_NOTE}"})

    # (4) provincial ask
    if re.search(r"\b(provincial|alberta|median|across)\b", q, re.I) and not match_community(q):
        p = prov_stats(unit, year)
        if not p:
            return jsonify({"refused": False, "answer":
                f"No {ul} survey values for {year} — that cell is a gap, not zero."})
        return jsonify({"refused": False, "answer":
            f"Provincial {ul} median, {year}: ${p['median']:,} (average rent, purpose-built, "
            f"$/month, nominal; median across n = {p['n']} reporting communities — computed, "
            f"no provincial rows exist in the source). {FIXED_NOTE}"})

    # (5) community ask
    csd = match_community(q)
    if csd:
        s = community_series(csd, unit)
        if not s:
            return jsonify({"refused": False, "answer":
                f"{csd} has no reported {ul} values in the survey — a gap, not zero rent."})
        if year not in s:
            years_near = sorted(s)
            return jsonify({"refused": False, "answer":
                f"{csd} has no {ul} value for {year} — a survey gap (never interpolated). "
                f"Reported years run {years_near[0]}–{years_near[-1]} "
                f"({len(s)} of them). Ask about one of those."})
        sub = {y: v for y, v in s.items() if y <= year}
        return jsonify({"refused": False, "answer": render_reading(csd, unit, sub)})

    # (6) fallback: provincial figure, stated as such
    p = prov_stats(unit, year)
    return jsonify({"refused": False, "answer":
        f"No community matched, so here is the provincial picture — {ul} median, {year}: "
        f"${p['median']:,} (n = {p['n']} communities). Name a community for its own reading. "
        f"{FIXED_NOTE}" if p else
        f"No {ul} values for {year} — that cell is a survey gap."})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
# build: critic-fix round 1
