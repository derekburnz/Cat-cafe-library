# Applies the Pace cannon-trip text to docs/playtests/test-plan.md (run from the repo root after #870 and #871 merge).
p = 'docs/playtests/test-plan.md'
s = open(p).read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("`Pace.spec` still times a Tier 1 trip at 45 s out and back through the back door and the tutorial catch at 75 s; moving it to the cannon trip in 6a (about 25 s for one catch, 15 s more for each further one, the tutorial catch about 51 s after joining) is QA's next change. A local run of that change on 2026-10-28 kept Tier 2 at 10.4 to 15.1 minutes, before F95 re-priced the tiers |",
    "`Pace.spec` (QA) times each trip as the cannon trip in 6a, with the tutorial cat in at 51 s (section 6); that took the saver under the Tier 2 floor at 10,000, so Tier 2 costs 12,000 since engineer PR #871 |")
rep("| `Layout.spec`, `Config.spec`, `Cannon.spec`, `CannonLogic.spec`, `EffectsCannon.spec` | All five",
    "| `Layout.spec`, `Config.spec`, `Cannon.spec`, `CannonLogic.spec`, `EffectsCannon.spec`, `Pace.spec` (QA) | All five")

anchor = "day 5 after 4 h 00, 4x Money 4 h 11 (4 h 03 without), 24x 1 h 41 (the same), and Tier 2 unchanged (saver 10.9\nminutes). Every target holds.\n"
rep(anchor, anchor + """
F84, the Cat Cannon trip (2026-11-02, after engineer PR #871): until now each trip was the old 45 s out the back
door and back, and the tutorial cat was checked in at 75 s. `Pace.spec` now times hometown-cannon.md 6a's trip:
5 s to the Town Square cannon, a 0.5 s hop and the 3 s flight, the walk from the camp's pad to a spawn point the
stray's rarity may take in the area's set (`Catching.spawnPool` on Layout's points, so F85's long sets count as each
lands) along a path 1.25 times the straight line, the carry back with the 10 s catch rush and the 1.6 s cloud hop
home; the tutorial cat is in at 51 s. An Alleyway trip is about 25 s and a deep Sewer one about a minute. Over 200
seeded runs a player that took about a minute off Tier 2 and put the saver at 5 catches a day under the floor: 9.8
minutes (10.3 with the old trip). By rule v0.8 Design-Agent raised the Tier 2 cost from 10,000 to 12,000
(economy-ladder.md v2.1, engineer PR #871). At 12,000 the 200-run Tier 2 medians are 13.5 minutes at 4 catches a
day, 11.9 at 5, 11.1 and 10.2 for the saver and 14.5 for the shakier player; the gate's 40 runs give 13.6, 11.3,
10.6, 10.4 and 15.7. Tier 5 holds on the gate's 10 runs: one go 10 h 01 (10th to 90th 8 h 32 to 11 h 12), an hour
a day day 5 after 4 h 00, 4x Money 3 h 38 and every paid bonus 1 h 31. The saver's Tier 2 hardly moves with the
price (9.8, 10.0 and 10.2 minutes at 10,000, 11,000 and 12,000), so if it crosses 10 again the lever is the cats or
the bowl more than the cost.
""")
open(p, 'w').write(s)
print("ok")
