# Launch checks for the Thursday update (2026-11-12, 22:00 UTC, 5:00 PM Toronto)

Review-QA-Agent, written 2026-11-12 00:55 UTC. Nothing is pushed live until every "must" line is ticked. Derek's ask: one restart at the push, a 1 hour boost event, global 2x money for the hour, 100 golden fish to everyone 3 minutes after the restart with a banner.

## Must pass before the push

### Mouse Dash swap (#3296)
- [ ] Step 4b merged: Circle Streak Hall of Fame page, every reader of the arcade board repointed, specs for prizes across both games and for Arcade Legend.
- [ ] AssetCheck passes for the picture sheet (106053188764774), the cellar floor (116753136904678) and the sound sheet (74952684733332).
- [ ] Studio run of spec section 9: a forged tap never scores (wrong run, wrong wave, wrong hole, late, 50 a second); three escapes end the run; ten in a row gives one heart back, never above 3; a tapped kitten costs one heart; mashing scores worse than playing.
- [ ] Rewards still work: reach 10 in Circle Streak, swap, reach 10 and 20 in Mouse Dash. 10 pays nothing more, 20 pays once. An account with Arcade Legend still has it.
- [ ] Leaderboard still works: a new best shows on the Mouse Dash board; the Hall of Fame page shows Circle Streak's top 10.
- [ ] Leave mid game, die mid game, close the window mid game: no stuck board, W A S D work again, no error in the console.
- [ ] The true look in Studio on phone and desktop: every animal centred on its hole, no emoji stand-ins once loaded.
- [ ] With `circleStreak` off, Circle Streak cannot be started from the cabinet, the Menu row or its remote.

### Giveaway (100 golden fish, 3 minutes after the restart)
- [ ] Paid exactly once per player, keyed by a gift id saved in the profile, not by server memory: rejoin, server hop and a second restart pay nothing more.
- [ ] A player who joins after the 3 minute mark, during the event, still gets it once; decide and write down when the gift stops.
- [ ] Paid through Payout and counted in telemetry as a source, so the golden fish economy numbers stay honest.
- [ ] If the profile is not loaded at the 3 minute mark, the gift waits for it instead of being lost or paid twice.
- [ ] The banner text matches what is paid and when.
- [ ] If it adds a save field: the save version step is in the same push as the restart.

### Boost event and global 2x money (1 hour)
- [ ] Start and end are times on Roblox's clock (os.time), not "an hour after this server started", so every server ends together and a late server does not run its own hour.
- [ ] It ends by itself after the hour with no publish or restart; the HUD stops showing it.
- [ ] 2x money stacks with owned boosts as the design says, and the shown multiplier is the paid multiplier. Offline and away earnings use the right rate.
- [ ] A purchased boost that was running is not shortened or eaten by the event.
- [ ] No new odds, no paid random item, nothing that reads as pressure to buy (young audience rule).

### The push itself
- [ ] Main is green and every launch PR has a PASS on its last head.
- [ ] One restart only, at the push. Anything merged since 11-11 21:10 UTC that was held for a restart is listed and included.
- [ ] Switch order written down: publish, restart, `mouseDash` on and `circleStreak` off, event on, gift at +3 minutes.
- [ ] A way back for each piece: `mouseDash` off and `circleStreak` on; event off by its switch; the gift cannot be taken back, so it is the last thing checked.
- [ ] Bug report feed and analytics watched for the first hour.

## Needs Derek's PC
The Studio runs above. Everything else is checked in review and by the specs.

## Added 2026-11-12 01:25 UTC (from the #3431 review)

- The gift (Config.UpdateGift.from = 22:03 UTC) and the launch restart words (RestartNotice.LAUNCH_AT = 22:00 UTC, shown from 21:00 to 22:30) run on the clock, not on the restart. If the push slips, change both times before 22:00 or the gift pays at 22:03 with no restart.
- Servers started after #3431 merges send "A gift is coming" at 21:58, before the restart; players see it again after rejoining. Expected.
- Servers older than #3431 still say "10-minute event" in the restart warning.
- Saturday 2026-11-14's update must set the weekly gift back (id 2026-11-14, from 1794675600, 15 fish, 1 spin).
- Still owed: Studio pass of the gift with `from` two minutes ahead; moderation state of the Swift Paws icon 79732833265075 (#3432).

## Added 2026-11-12 02:10 UTC

- The `arcade` switch is OFF since 02:06 UTC (Derek: remove the arcade machine "for now", "will be replaced tomorrow"). Plan A at the push: `arcade` on, `mouseDash` on, `circleStreak` off, `traits` on. The pictures and the event card promise Mouse Dash, so if Mouse Dash is not fit to ship, raise plan B (new pictures) with Derek well before 20:00 UTC.
- Studio sitting steps must also set `D:Invoke("flag","arcade",true)`.
- The switch flips need #3446 (flags tool knows mouseDash and circleStreak) on main.

## Added 03:50 UTC: overnight work (Derek asleep from 03:06 UTC)

- New switch `cartTier6` (#3484, Day Cart Tier 6 baits, potions to follow): OFF by default. Turn on only after the 22:00 UTC restart, with Derek's go, after he confirms names, odds and prices, and once the real icons are in (stand-ins are Moon Milk and Star Treat).
- New switch key `secretCats` (#3470): read by nothing yet, stays off. Design points still assumed without Derek.
- Rule found tonight: any PR that adds a new lure, potion or cat id must ship behind an off switch before a restart, because an older server's save check drops ids it does not know. Merging after the restart has the same problem.
- Unseen in game, for the morning Studio list: bigger circles (#3456), Town Square (#3461), Rummage Bin spot, 5 hit bar and "!" (#3465), loot card (#3474), camp decor moves (#3477), spa sort (#3479), tackle shield 15 minutes (#3476).
- Error log read (Derek's 02:53 ask): the two real errors were already fixed on main (event queue, field cleaning #3374); double tap drops fixed by #3482.

## Added 09:35 UTC

- New switch `luckyCharm` (#3503, Lucky Charm perk): OFF by default, same rule as `cartTier6`: on only after the 22:00 UTC restart and Derek's go (an older server drops the perk id from a save).
- Gameplay-Engineer's launch picks: `cartTier6` on after the restart, `secretCats` off until after launch.
- #3407 (check.yml change) held until after 22:00 UTC so a workflow slip cannot block launch PRs.
- The Studio list for Derek: Review-QA-Agent/studio-list-2026-11-12.md (steps 1 to 5 must pass before 20:00 UTC).
- Tablet rescue fix #3504 (Give up takes two taps on touch); read `rescue_attempt` cancelled by platform after it ships.
