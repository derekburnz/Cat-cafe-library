#!/usr/bin/env python3
"""Build funnels-<stamp>.json for render-funnels.js from a parsed analytics run (parse.py output).

Usage: python3 -I v7-funnels.py parsed.txt out.json [baseline.json]
- Reads overall and by-Platform FunnelUserTotalCount for onboarding_v7 and playtime_v1.
- Step names below match PR #3697 (onboarding_v7 27 steps, playtime_v1 16 steps).
- Rescue steps are not in v7 (Derek 2026-11-13). Day 7 numbers are not used (too early, Derek).
- baseline.json (optional): an older v7 funnels JSON only (v6 steps mean other things, so a v6 baseline misleads); its first funnel becomes the "before" column where names match.
Fill "good", "todo", "headline", "asOf", "window" and "sampleNote" by hand before rendering.\nWatch: first_table reads near 100% from the table start build (#3679, ~04:00 UTC Nov 13).
"""
import json, re, sys

V7 = ["joined","loaded","first_move","first_cannon","entered_alley","near_stray","catch_started","first_catch",
      "first_checkin","first_role_assigned","second_cat","first_table","bowl_bought","first_bait",
      "first_bait_resolved","tier_2","park_catch","tier_3","neighbourhood_catch","tier_4","woods_catch",
      "tier_5","sewer_catch","tier_6","desert_catch","tier_7","ruins_catch"]
PT = ["joined","moved","30 s","1 min","2 min","3 min","4 min","5 min","10 min","15 min","30 min","1 h","2 h",
      "3 h","6 h","12 h"]

def blocks(path):
    cur = None; out = {}
    for line in open(path):
        line = line.rstrip("\n")
        if line.startswith("Q FunnelUserTotalCount"):
            m = re.search(r"'FunnelName', \['([a-z0-9_]+)'\]", line)
            p = re.search(r"'Platform', \['([A-Za-z]+)'\]", line)
            cur = (m.group(1) if m else None, p.group(1) if p else "All")
            out[cur] = {}
        elif line.startswith("Q "):
            cur = None
        elif cur and re.match(r"\s+\d+: ", line):
            k, v = line.strip().split(": ", 1)
            try:
                out[cur][int(k)] = int(float(v))
            except ValueError:
                pass
    return out

def label(n):
    return n.replace("_", " ").replace("neighbourhood", "Neighbourhood").capitalize()

def steps(counts, names):
    return [[label(n), None, counts.get(i + 1)] for i, n in enumerate(names)]

def drops(counts, names, top=4):
    d = []
    for i in range(1, len(names)):
        a, b = counts.get(i), counts.get(i + 1)
        if a and b is not None and a > 0:
            d.append((a - b, names[i - 1], names[i], round(100 * (a - b) / a)))
    d.sort(reverse=True)
    return "; ".join(f"{x} to {y}: {n} lost ({p}%)" for n, x, y, p in d[:top])

def main():
    parsed, out = sys.argv[1], sys.argv[2]
    b = blocks(parsed)
    funnels = []
    for key, names, title, marks in (("onboarding_v7", V7, "Onboarding v7: only the steps a player must pass",
                                      ("first_catch", "tier_2")),
                                     ("playtime_v1", PT, "Playtime: how long new players stay (account play time)",
                                      ("5 min", "30 min"))):
        allc = b.get((key, "All"), {})
        if not allc:
            continue
        joined = allc.get(1) or 0
        dev = []
        for plat in ("Phone", "Tablet", "Computer", "Console"):
            c = b.get((key, plat), {})
            if c.get(1):
                parts = [f"{round(100*(c.get(names.index(m)+1) or 0)/c[1])}% {m}" for m in marks]
                dev.append(f"{plat} {c[1]} joined, " + ", ".join(parts))
        funnels.append({"name": title, "sub": "Players who started on this funnel version.",
                        "before": None, "after": f"{joined} players",
                        "steps": steps(allc, names),
                        "good": [], "todo": [],
                        "bad": [x for x in drops(allc, names, 3).split("; ") if x],
                        "extra": "Biggest drops: " + drops(allc, names) + (". By device: " + "; ".join(dev) if dev else "")})
    if len(sys.argv) > 3:
        base = json.load(open(sys.argv[3]))["funnels"][0]
        bmap = {s[0].lower(): s[2] for s in base["steps"]}
        if funnels:
            funnels[0]["before"] = base.get("after")
            for s in funnels[0]["steps"]:
                s[1] = bmap.get(s[0].lower())
    json.dump({"title": "Catch a Cat Cafe funnels (v7 and playtime)", "asOf": "", "window": "", "sampleNote": "",
               "headline": "", "funnels": funnels}, open(out, "w"), indent=1)
    print(out, [f["name"] for f in funnels])

main()
