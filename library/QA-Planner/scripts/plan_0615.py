#!/usr/bin/env python3
"""QA: F60 night pay and night bait (#482, #484, #485, #487), F61 tip piles and rich visitors (#486, #488), Tier 2 re-time."""
import sys

path = sys.argv[1]
text = open(path, encoding="utf-8").read()


def sub(old, new):
    global text
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"expected one match, found {count}: {old[:90]!r}")
    text = text.replace(old, new)


def after_row(prefix, new_row):
    global text
    start = text.index("\n" + prefix) + 1
    end = text.index("\n", start)
    text = text[: end + 1] + new_row + "\n" + text[end + 1 :]


# Front matter
sub(
    "invisible walls on its hedge rows and outer walls, with hedges 8 to 8.8 high (#466).",
    "invisible walls on its hedge rows and outer walls, with hedges 8 to 8.8 high (#466); F60 night at full pay with\nfood set at night waiting half (#482, #484, #485, #487); F61 tip piles on the tables and rich visitors worth 120 s\nat 10% a minute (#486, the till's Collect #488). With F60 and F61 in, `Pace.spec` re-times Tier 2 at about 15\nminutes (section 6).",
)

# 3.1 rows
sub(
    "Tier 2 takes more than 10 minutes on cafe income alone and every rank up costs at least five times the one before) | data-model 5, 6, 11, 14; features 8 |",
    "Tier 2 takes more than 10 minutes on cafe income alone and every rank up costs at least five times the one before) | data-model 5, 6, 11, 14; features 8 |\n"
    "| `Pace.spec` | The loop script's Tier 2 in numbers (QA, F60 and F61's \"QA re-times Tier 2\"): a second by second run of a new player on the real shared code (Economy's income, settle, XP and blockers, the Clock, the Catalog's prices, odds, first catch rewards, Tip Jar and Index prizes, EquipBest, Catching and CatStats), joining at a random point of a running server's day: the tutorial Common at 75 s, 4 or 5 Alleyway trips a day while the sunrise wave lasts, home between trips and all night, every tip pile and rich visitor collected at home, bait kept going, the rank up the moment it is allowed and otherwise the cheapest open shop item, or only the tables and the bait bowl. The median of 40 seeded runs reaches Tier 2 in 10 to 20 minutes, and the cats are ready before the coins | data-model 11 and 12, features 8, F60, F61 |",
)
sub(
    "| F31 | `Economy.spec` | Settle across a phase boundary integrates 1.0 by day and 0.6 by night; offline pays the day rate; rich tip `max(50, floor(dayRate x 45))` |",
    "| F31, F60, F61 | `Economy.spec` | Settle across a phase boundary integrates 1.0 by day and NightIncomeMultiplier by night (0.6 until F60, 1 since engineer PR #482, so the rate never drops at dusk); offline pays the day rate; rich tip `max(50, floor(dayRate x 120))` (F61, engineer PR #486; 45 s before); a tip pile `max(5, floor(dayRate x 6))`; food set at night waits half (300 s, 240 with the Big Bowl) |",
)
sub(
    "CustomerSpawnSecondsNight gone, NightIncomeMultiplier still 0.6;",
    "CustomerSpawnSecondsNight gone, NightIncomeMultiplier 1 since F60 (0.6 before);",
)
sub(
    "each All Cats claim takes exactly its whole percent off the bait wait,",
    "each All Cats claim takes exactly its whole percent off the bait wait (and off F60's half night wait, 300 s down to 186 and the Big Bowl's 240 to 148, with the bowl's screen, `FoodOdds.waitSeconds`, promising the server's wait by day and by night),",
)
after_row(
    "| `RichTipState.spec` |",
    "| `TillTips.spec` | The till's Collect button for tip piles (ui-designer, F61, UI PR #488; QA edges): the waiting total only while a pile waits, junk and non-finite attributes reading 0; the box it shows in is the plot, front garden to yard and a stud wider than the walls; the till on the counter top. QA: the box agrees with the server's CollectTips box (`Layout.plot.frontGarden` to the yard) a hair either side of every edge, the till over `Layout.plot.counter`, negative totals and counts read 0 | data-model 12 |",
)

# S9 night bait, S10 night pay, S16 rich visitor
sub(
    "Then `Debug.baitReady()` (returns the rolled catId) and Tame; repeat with Let go. Once on a fresh profile at tutorial step 4 |",
    "Then `Debug.baitReady()` (returns the rolled catId) and Tame; repeat with Let go. Once on a fresh profile at tutorial step 4. F60 (engineer PRs #482 and #487, UI PR #485): `Debug.setPhase(\"night\")` and look at the empty bowl's chip, put Kibble in, rejoin and let sunrise come; once more with the Big Bowl (buy it at the Market after `D:Invoke(\"setFish\", nil, 1000)`) by night and by day |",
)
sub(
    "on an older save already at step 4 with food in, the strip reads \"A cat is on its way to your bowl\" | F28 |",
    "on an older save already at step 4 with food in, the strip reads \"A cat is on its way to your bowl\". At night the empty bowl's chip reads \"Half wait now\" behind a moon and the bowl screen says night bait waits half; Kibble set then toasts \"Kibble is in the bowl. A cat will come by in 5 minutes. Night bait: half the wait.\", `BaitReadyAt` is `os.time() + 300` (240 with the Big Bowl, \"4 minutes\"), the countdown shows a moon and neither the rejoin nor sunrise moves it; by day the Big Bowl's wait is 8:00 | F28, F60 |",
)
sub(
    "Rate drops to 60% within one sync (hook: `snapshot.incomePerSecond`) and stays there all night, with a \"Tips 60%\" chip under the clock (F60 makes night pay 100%; until it lands 60% is the build), and recovers at dawn.",
    "The rate stays the same at dusk and all night (F60, engineer PR #482: night pays in full; hook: `snapshot.incomePerSecond`), and no \"Tips 60%\" chip shows under the clock.",
)
sub(
    "a rich customer already seated stays until its tip is paid, but no new one comes at night.",
    "a rich customer still waiting leaves at nightfall unpaid and no new one comes at night (S16); the day's tip piles stay on the tables all night and no new pile comes (S54).",
)
sub(
    "`RichTipAmount = max(50, floor(dayRate x 45))`",
    "`RichTipAmount = max(50, floor(dayRate x 120))` (F61, engineer PR #486; 45 s before, and the chance a minute 10% where it was 15%)",
)

# S54 tip piles
after_row(
    "| S53 Door sets and cat flaps",
    "| S54 Tip piles (F61; engineer PR #486, UI PR #488) | By day at a cafe with a table and income, note Tips/s. Stand inside the cafe away from the tables for 5 minutes (`Debug.setPhase(\"day\")` first); then walk past the tables. Go out to the Alleyway for 4 minutes and come back to stand by the till without touching a pile; press its Collect. `D:Invoke(\"tipPiles\", nil, 6)`, then `Debug.setPhase(\"night\")` and wait a minute, then walk past them. `D:Invoke(\"tipPiles\", nil, 3)` and leave the game; rejoin. A second client stands in your cafe while piles wait. Read `telemetry(10)` | A small pile of coins appears on a table every 30 s by day, each worth `max(5, floor(dayRate x 6))` (6 s of Tips/s), on the table a customer just left, round the middle so table 1's rich tip keeps the centre. Walking within 8 studs of one collects every waiting pile at once: they vanish, \"+$X\" floats with the total, coins rise by it and the `tipPile` sound plays; 5 minutes at home make 10 piles. Out in the areas the piles stop at 6 and no more come. The till shows one green \"Collect $X\" only while you stand on your own plot (front garden to yard), and pressing it pays the same. At night no new pile comes and the day's piles wait on the tables until collected. Piles left when you leave are gone, not paid, and the rejoin starts with none. The second client sees your piles but walking past them pays nothing and shows them no Collect. `source tip_pile` lines log each collect | data-model 12, F61 done when |",
)

# 4.4 abuse row
anchor = "| Rich tip none (manual) |"
sub(
    anchor,
    "| Collect tips (manual; engineer PR #486) | With 3 piles waiting: B fires `CollectTips()` from A's cafe; A fires it from the street outside its front garden; A fires it 20 times in one second from inside; A fires it with no piles; A leaves and B claims the plot, then fires it | B is never paid A's piles and they stay; from the street nothing happens; the burst pays the three piles once (the rest dropped by the 2 a second limit or finding none); with no piles nothing happens; after A leaves the piles are gone and B's new cafe starts with none |\n"
    + anchor,
)

# Section 5 checklist
sub(
    "- [ ] F31 and F44: the rate drops to 60% at nightfall and recovers at dawn;",
    "- [ ] F60 and F61: the rate stays the same at nightfall; food set at night waits 5:00 (4:00 with the Big Bowl); a tip pile every 30 s by day, up to 6, paid only when collected at the cafe (S54); Tier 2 in 10 to 20 minutes (`Pace.spec`)\n"
    "- [ ] F31 and F44: since F60 the rate keeps its day value at nightfall;",
)
sub(
    "a rich tip pays 45 s of the day rate only when you collect it, and never comes at night",
    "a rich tip pays 120 s of the day rate (F61) only when you collect it, and never comes at night",
)

# Section 6 loop script
sub(
    "The first night comes 5 minutes after the\n   server opened (F66): the areas close, the rate drops to 60% and the cafe closes until sunrise 90 s later.",
    "The first night comes 5 minutes after the\n   server opened (F66): the areas close, the rate stays the same (F60) and the cafe closes until sunrise 90 s later.\n   From Table 1 on a tip pile comes to a table every 30 s by day (F61); walk past them to collect.",
)
sub(
    "Tier 2 is reached in 10 to 20 minutes of normal play (time it on two\nfresh accounts and record the minute; the v0.13.6 pace model, data-model 11, puts it at about 16).",
    "Tier 2 is reached in 10 to 20 minutes of normal play (time it on two\nfresh accounts and record the minute). `Pace.spec` re-timed it with F60 and F61 on 2026-10-28: the median of 200\nseeded runs is 15.4 minutes at 4 catches a day and 14.8 at 5 (10th to 90th about 8 to 21), with the 5 cats ready\nat about 9 to 10 minutes, so the coins come last as v0.13.6 wants; a player who buys only the tables and the bait\nbowl before ranking up gets there in about 12 (11.6 to 12.8). The data-model 11 model's 12 minutes for F60 and F61\nmatches that player. Both sit inside the window, so the tier costs stay.",
)

open(path, "w", encoding="utf-8").write(text)
print("plan 0615 applied")
