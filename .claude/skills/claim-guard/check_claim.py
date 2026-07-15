#!/usr/bin/env python3
"""
claim-guard / check_claim.py  (ADVISORY LINTER)

Reads draft user-facing text for Alberta Rent Watch and flags the claims the spec
forbids (CLAUDE.md sec.2 "must-never-produce"). Advisory: it flags, the writer
rewrites. Mirrors the fire project's claim-guard.

Exit 0 = no flags. Exit 2 = at least one flag.

Usage:
    python check_claim.py "<text>"
    python check_claim.py --file draft.txt
    echo "<text>" | python check_claim.py -
"""
import sys
import re

# (rule_id, compiled pattern, message, suggested fix)
RULES = [
    ("rule-1 market-rent",
     re.compile(r"\b(market\s*rent|all\s*rentals|rental\s*market\s*(rate|price)|"
                r"typical\s*rent\s*(in|for)\s*the\s*market)\b", re.I),
     "This is CMHC purpose-built apartment rent only - not the whole rental market.",
     'Use "average rent, purpose-built [unit type], $/month, nominal".'),
    ("rule-2 vacancy-supply",
     re.compile(r"\b(vacanc(y|ies)|availab(le|ility)\s*(units|rate)|housing\s*supply|"
                r"units?\s*(available|on\s*the\s*market)|shortage\s*of\s*(units|rentals))\b", re.I),
     "No vacancy/availability/supply data exists in this dataset.",
     "Remove the claim, or refuse and log if it was a user ask."),
    ("rule-3 affordability",
     re.compile(r"\b(un)?afford(able|ability)\b|rent[-\s]?to[-\s]?income|income\s*share|cost[-\s]?burden(ed)?|30%\s*of\s*income", re.I),
     "Affordability needs an income dataset that is not joined in.",
     "Report rent level/growth vs baseline only; refuse affordability verdicts."),
    ("rule-4 sub-city",
     re.compile(r"\b(neighbou?rhood|downtown|suburb(an)?|district|postal\s*code|"
                r"street|address)\b", re.I),
     "Data is municipality-level only; no sub-city figures exist.",
     "Report at the community (municipality) level."),
    ("rule-5 causal-forecast",
     re.compile(r"\b(caused?\s*by|because\s*of|due\s*to|led\s*to|driven\s*by|"
                r"will\s+(rise|fall|increase|decrease|hit|reach)|predict(s|ed)?|"
                r"is\s*going\s*to\s+(rise|fall|increase|decrease))\b", re.I),
     "This is monitoring, not inference; no causal claims or certain forecasts.",
     'Use descriptive language ("rose faster than", "sits above the norm").'),
    ("rule-7 provincial-without-N",
     re.compile(r"\bprovincial\s*(median|average|norm)\b(?![^.;]{0,80}n\s*=)", re.I),
     "Every provincial figure must state how many communities reported.",
     'Append "(n = X communities)".'),
]

# rule-6: two years >= 10 apart in one sentence with no nominal/real label
YEAR = re.compile(r"\b(19[89]\d|20[0-2]\d)\b")
ERA_LABEL = re.compile(r"\b(nominal|real|inflation|cpi|constant\s*dollars|"
                       r"today'?s\s*dollars)\b", re.I)

# Unsupported user REQUEST -> refusal candidate
REFUSAL = re.compile(r"\b(vacanc(y|ies)|afford(able|ability)|rent[-\s]?to[-\s]?income|"
                     r"neighbou?rhood|downtown|condo|basement\s*suite|"
                     r"secondary\s*market|airbnb)\b", re.I)

# Approved disclaimers: text that DENIES the forbidden reading is not a violation.
DISCLAIMER = re.compile(
    r"\bnot\b[^.;]{0,60}\b(afford|vacanc|condo|secondary\s*market|all\s*rentals|"
    r"market\s*rent|neighbou?rhood)\w*[^.;]{0,20}", re.I)


def strip_disclaimers(text):
    return DISCLAIMER.sub(" ", text)


def lint(text):
    flags = []
    for rid, pat, msg, fix in RULES:
        for m in pat.finditer(text):
            flags.append((rid, m.group(0).strip(), msg, fix))
    # rule-6: cross-era nominal comparison, sentence by sentence
    for sent in re.split(r"[.;\n]", text):
        yrs = sorted({int(y) for y in YEAR.findall(sent)})
        if len(yrs) >= 2 and (yrs[-1] - yrs[0]) >= 10 and not ERA_LABEL.search(sent):
            flags.append(("rule-6 cross-era-unlabelled",
                          f"{yrs[0]} vs {yrs[-1]}",
                          "Years >=10 apart compared without a nominal/real label.",
                          'State "nominal $" or show the CPI-adjusted (real) view.'))
    return flags


def main():
    args = sys.argv[1:]
    if not args:
        print('usage: check_claim.py "<text>" | --file f | -')
        return 2
    if args[0] == "--file":
        text = open(args[1], encoding="utf-8").read()
    elif args[0] == "-":
        text = sys.stdin.read()
    else:
        text = " ".join(args)

    raw = text
    text = strip_disclaimers(text)
    flags = lint(text)

    if REFUSAL.search(strip_disclaimers(raw)):
        print("REFUSAL: request/text touches an unsupported topic "
              "(vacancy, affordability, sub-city, or secondary-market rent).")
        print("  -> If this is a user ask: decline, explain the data cannot support "
              "it, and append to refusal_log.csv (timestamp, request, reason).")

    if not flags:
        print("claim-guard: PASS - no forbidden claims detected.")
        return 0

    print(f"claim-guard: {len(flags)} flag(s) (advisory - rewrite before shipping):")
    for rid, span, msg, fix in flags:
        print(f'  [{rid}] matched: "{span}"')
        print(f"      why: {msg}")
        print(f"      fix: {fix}")
    return 2


if __name__ == "__main__":
    sys.exit(main())
