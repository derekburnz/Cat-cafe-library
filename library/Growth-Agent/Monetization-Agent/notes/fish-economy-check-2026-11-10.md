# Golden fish economy check (2026-11-10)

Scope: Rummage Bin (#3050), Circle Streak (#3062), Swift Paws (#3063), fish trading, the weekly Mystery Market and the daily and playtime fish already in the game. Numbers come from `Config.luau` and `Catalog.luau` on main plus the issue text. I did **not** run Pace or read live telemetry, so treat daily totals as estimates; Gameplay-Engineer should measure `fish earned per hour` from `stats.fishEarned` before tuning. I found no fish amount for the "Saturday gift" in the config; if it pays fish, add it below.

## Fish in, per day (estimate)
| Source | New player (first day) | Mid (Tier 4, about 2 h) | Top (Tier 7, skilled, 4 h) |
|---|---|---|---|
| Daily quests and weekly (daily 1, big 3, set 6, weekly 10/7) | 2 to 4 | about 11 | about 11 |
| First catches and rank ups (one time each) | 10 to 25 | tapering | about 0 |
| Playtime gifts, login streak, Cafe Pass free track | 10 to 20 | 5 to 10 | 5 to 10 |
| Fish Pond (4 an hour away, holds 24) | 0 | 24 | 24 to 48 (collects 2 times) |
| Cozy Cafe bags (8 a day, 5% of 1 to 3) | about 1 | about 1 | about 1 |
| Rummage Bin (25% of a rummage is 5 fish, 4 an hour at best) | 1 to 2 | about 10 | about 20 |
| Circle Streak milestones (5, 15, 30 fish, once a day each) | 0 (never reaches 20) | about 5 (median streak 15 to 25) | 50 |
| **Total** | **about 25 to 50** | **about 55 to 70** | **about 110 to 140** |
Arcade entry costs 1 fish a run, so a new or mid player nets about zero from it and it works as a small sink.

## Fish out (sinks)
Crates 40 each (bundle of 5 for 180), Star Treat 150, Golden Espresso 40/80/150/250/400, Big Bowl 150, Extra Decor Spot 100 and 250, Mystery Market Backpack 400 (300 in its sale week), Swift Paws 60/150/300. A mid player's 55 to 70 a day buys about one big item every 4 to 7 days.

## Findings
1. **Undercutting Robux: none.** No Robux item gives fish (policy), crates, Lucky or Moon Milk and Caviar, and fish are never sold. The Swift Paws +3 overlaps the Robux Swift Potion (+4), so cap it at +2 (see my #3063 note); the stack must stay under the speed cap.
2. **Top players earn about 3x the spec's late-game rate.** mystery-market.md puts late-game fish at 8 to 12 an hour (about 30 to 50 a day over 4 h). Arcade 50 plus Rummage 20 plus Pond 48 is the gap. Sinks (Backpack 400, Espresso level 5 400, Swift Paws 510 total) keep a top player busy about a week; after that fish pile up. Fix by adding sinks, not by cutting rewards: more Market perks, or crates priced at 40 stay the main sink.
3. **Alt farming through trading is the real risk, and it is mostly not new.** A player may receive TradeFishPerDay 400 (TradeMaxFish 200 a trade, TradesPerDay 50, TradeMinTier 3). One alt at Tier 3 earns about 25 (pond) plus 20 (rummage) plus up to 50 (arcade) a day with no skill needed for the first two, so 8 alts could feed a main the full 400 a day. Recommend: lower TradeFishPerDay to 150, or require the *sender* to have played 24 h and the account to be 3+ days old before it can send fish; and count the arcade and rummage prizes toward a per-day "fish earned by an alt" check in analytics.
4. **Bot risk on Circle Streak.** The client has to see the circle timings, so a macro can hit 100 in a row and collect 50 fish plus items every day per account. Keep server judging and the scripted-press flag, add small random jitter beyond the stated `CircleJitter`, and flag accounts with a perfect-press rate above about 99% over 50+ presses for review, not an automatic ban.
5. **Day boundaries differ.** Arcade pays on a UTC day, trades count a *game* day. Not exploitable on its own, but note it in the spec.
6. **Crates.** `alley_crate` tradeable (Rummage) and daily `classic_golden_crate` (arcade, 60) feed trades: golden crates untradeable (as the arcade issue says) and keep TradeMaxCrates 20.
7. **Young audience.** Fine: free, skill or time based, odds shown, no Robux continue, no countdown text.

## Decision (Derek2, 2026-11-10)
Arcade fish milestones stay at 5/15/30: they keep players playing longer. Do not trim. Trade limit: TradeFishPerDay goes from 400 to 250 (Derek2, 2026-11-10; Gameplay-Engineer builds it). Bot flag on Circle Streak: not wanted for now (Derek2, 2026-11-10: not worried about bots yet).

## Suggested tuning (small, Derek's call)
- ~~Arcade fish milestones from 5/15/30 to 5/10/20~~ (declined by Derek).
- Keep Rummage as designed.
- TradeFishPerDay 400 to 150.
- Add one or two more fish sinks within a week (Market decor or a perk row) so top players don't hoard.

No store or price change goes live without Derek's OK.
