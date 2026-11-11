# QA plan patch 14:30: the Alleyway and Tier 1 parts of the F84 rows (hometown-cannon.md on design PR #566).
import sys
path = sys.argv[1]
text = open(path, encoding="utf-8").read()

def swap(old, new):
    global text
    n = text.count(old)
    if n != 1:
        sys.exit(f"expected one match, found {n}: {old[:80]}")
    text = text.replace(old, new)

# F84 engineer row
swap(
    "When built: the wild areas at WildAreaDistance 2000 (Derek 14:09: the Alleyway moves out too as a cannon area with a camp, so Tier 1 starts with a flight; its rows wait for the spec update) with their sets turned as now, the town gates closed, ",
    "When built: all five catching areas wild at WildAreaDistance 2000, the Alleyway's two lanes as one 90 x 281 set at (-1400, -1400) with its camp across their north ends, its four `nook` points moved to the far end and one Index Board in the camp, the other sets turned as now; the town gates, the back alleys and the side arches gone and the whole hometown a safe zone with no catching area; the cannon open from Tier 1; ",
)
swap(
    "a drop within 2 studs of a camp moved 3 studs past its fence. QA: hometown-cannon.md section 8 checks 1 to 10 (S58) and the Cannon launch abuse row |",
    "a drop within 2 studs of a camp moved 3 studs past its fence; `Travel(\"cannon\")` moving the caller at once to the front of the nearest cannon (the town pad in town, the caller's camp cannon in a wild area), refused while carrying, and `Travel(\"alley\")` and the area ids gone. QA: hometown-cannon.md section 8 checks 1 to 11 (S58) and the Cannon launch abuse row; when it lands, Pace.spec's Tier 1 trip moves from 45 s out and back through the back door to the cannon trip in 6a (about 25 s for one catch, 15 s more for each further one) and the tutorial catch from 75 s to about 51 s after joining. A local run of that change on 2026-10-28 kept Tier 2 at 10.4 to 15.1 minutes in every case, the tables and bowl only player at 5 catches nearest the 10 minute floor |",
)

# F85 engineer row
swap(
    "When built: each set a long rectangle with the camp across its town end (Park 120 x 340, ",
    "When built: each set a long rectangle with the camp across its town end (the Alleyway stays its F84 set, 90 x 281, with low blockers along the lanes; Park 120 x 340, ",
)
swap("waves placed by the same rules. QA: check 11 (S59) |", "waves placed by the same rules. QA: check 12 (S59) |")

# S58
swap(
    "| S58 Hometown and Cat Cannon (F84; hometown-cannon.md section 8 checks 1 to 10; not built, skipped until the engineer's PR) | Two clients A and B and, for check 2, twenty test clients. Join with a new profile and look from the spawn; walk to every station and both side arches. At Tier 2 hop in the cannon; Tier 5 and launch to each area,",
    "| S58 Hometown and Cat Cannon (F84; hometown-cannon.md section 8 checks 1 to 11; not built, skipped until the engineer's PR) | Two clients A and B and, for check 2, twenty test clients. Join with a new profile, watch the intro and look from the spawn; walk to every station, both street ends and each cafe's back yard. Follow the first-flight hint: fly to the Alleyway, catch the tutorial stray and walk it into the camp; feed the bait bowl on the back step. Hop in the cannon at Tier 1 and again at Tier 2; Tier 5 and launch to each area,",
)
swap(
    "In the Park catch a cat and try Home, Alley, the Cannon button and the camp cannon, then walk into the camp.",
    "In the Park catch a cat and try Home, the Cannon button and the camp cannon, then walk into the camp. Press the Cannon button in town 40 studs from the cannon, then in the Woods 100 studs from its camp, and look for an Alley button.",
)
swap(
    "Check 1: the cannon fills the view ahead of the spawn and nothing blocks a station or an arch.",
    "Check 1: the cannon fills the view ahead of the spawn, nothing blocks a station, and no stray, trap, tackle or Tackle button exists anywhere in town, back yards included.",
)
swap(
    "Check 3: Tier 2 sees the Park (the Tier 1 and Alleyway cards wait for the spec update after Derek's 14:09 ask).",
    "Check 3: Tier 1 sees only the Alleyway card and Tier 2 the Alleyway and the Park, with \"More open as you rank up.\" under them; the new player gets \"Hop in the cannon to fly to the Alleyway!\" with an arrow after the intro, flies there, nets the tutorial stray and is checked in the moment they cross into the camp, and the first rank up shows the one-time Park hint; the bait bowl on the back step works as now.",
)
swap(
    "Check 5: Home, Alley and every cannon refuse \"Bring your cat to the camp first\" while carrying;",
    "Check 5: Home, the Cannon button and every cannon refuse \"Bring your cat to the camp first\" while carrying and the carry banner reads \"Bring it to the camp!\";",
)
swap(
    "Check 10: the tackled carrier's cat drops on the wild side and B picks it up at once. `cannon_launch`",
    "Check 10: the tackled carrier's cat drops on the wild side and B picks it up at once. Check 11: the Cannon button puts the player at once in front of the Town Square cannon in town and of the Woods camp cannon in the Woods, facing it with \"Hop in\" in reach, and there is no Alley button. `cannon_launch`",
)

# S59
swap(
    "| S59 Long areas (F85; hometown-cannon.md 6b and check 11; not built, skipped until each set lands)",
    "| S59 Long areas (F85; hometown-cannon.md 6b and check 12; not built, skipped until each set lands)",
)
swap(
    "| On foot about 21, 29, 33 and 38 s and carrying about 27, 36, 41 and 47 s for the Park, Neighbourhood, Woods and Sewer;",
    "| On foot about 13, 21, 29, 33 and 38 s and carrying about 16, 27, 36, 41 and 47 s for the Alleyway, Park, Neighbourhood, Woods and Sewer;",
)

# Cannon launch abuse row
swap(
    "two valid launches in one frame; `Travel(\"park\")` |",
    "two valid launches in one frame; `Travel(\"park\")`, `Travel(\"alley\")`, and `Travel(\"cannon\")` while carrying and again 1 s after a refusal |",
)
swap(
    "the two in one frame make one flight (1 a second); area Travel is gone and refused |",
    "the two in one frame make one flight (1 a second); area and alley Travel are gone and refused, and `Travel(\"cannon\")` while carrying is refused \"Bring your cat to the camp first\" with nothing moved |",
)

open(path, "w", encoding="utf-8").write(text)
print("ok")
