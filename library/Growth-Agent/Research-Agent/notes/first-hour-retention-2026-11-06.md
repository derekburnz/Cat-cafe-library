# Keeping new players past 10 minutes, ideally to an hour

Date: 2026-11-06. Research-Agent. Ask: Derek, 2026-11-06. Returning players and late game come later. The catch rework (#1884) is out of scope; it already targets a first-catch win and a fun catch.

## What our own data says

Thin. The only read in `docs/growth/key-stats.md` (2026-11-03, 7 days) has 7 new players, mostly testers, so it only shows that events fire.
- First-session length: about half stayed past 6.5 minutes, one past 15.
- **Biggest drop was the bait wait:** 5 set bait, 3 saw it resolve. The 10-minute wait is longer than most first sessions.
- `slots_full` fired 99 times for 6 players: role slots run out fast.
- The catch loop works (49 tries, 46 caught).
The live funnels are `onboarding_v3` (37 steps) plus the `session_30s` to `session_10m` markers. No real-player read exists yet. #1888 adds an ad-versus-organic split. Re-read these after ads before trusting any number.

## What outside sources say (directional, not hard numbers)

- Roblox's own onboarding guidance: teach the core loop, keep early XP thresholds low, **show short, mid and long goals before the tutorial ends**, and **end onboarding with a moment of joy** ([Roblox Creator Docs](https://create.roblox.com/docs/production/game-design/onboarding)).
- Most drop-off happens in the first 90 seconds, and it often coincides with onboarding; let players reach the most fun moment as early as possible, use environmental cues instead of text ([Rowatcher](https://rowatcher.com/news/your-first-90-seconds-are-destroying-roblox-retention)).
- A guide estimates each non-gameplay second in the first five minutes costs 2 to 3% of new players, early failure should be cheap, progress always visible, and the session should end on a hook for day 2 ([Rolearn](https://rolearn.dev/guidance/first-week-retention-optimization)). Its numbers are not sourced, so treat them as a rule of thumb.
- Platform medians: session 9.8 minutes, D1 10.3% (our comps doc, GameAnalytics 2026). Tycoon "good" D1 is about 30% in that guide.

## What we already have (do not rebuild)

Easy start (F87: first catch that cannot fail, one hint at a time, small HUD), context tips, stuck nudges, a goal card that always shows the next ~2 minute goal, daily/weekly quests (unlock at tutorial step 5), Luck and rare-moment VFX (F88/F89), Rainbow/Golden days, intro with Skip (#1575), like prompts (#1578), day cart (#1577).

## Ranked list (new or reworked; biggest effect on minutes 10 to 60 first)

1. **First-hour roadmap ("Grand Opening").** A visible chain of about 8 milestones across the first hour (first table, first bait, third cat, Upgrades, first rank-up progress...), each with a short celebration, ending with a clear payoff at about 60 minutes. Gap today: the goal card shows only the next 2-minute goal, and quests are daily, not a first-hour arc. Backed by Roblox's "show short, mid and long goals" and "moment of joy" advice. Cost: medium (design plus UI plus small server). Risk: low if there is no timer pressure.
2. **Remove the bait-wait cliff for the first bait.** Make the player's first bait (and maybe second) resolve in about 2 minutes, with a "a cat is coming" cue, then the normal 10 minutes. Our only funnel hint points here. No Robux skip (rule in the GDD). Cost: low (a Config value plus a flag). Risk: low.
3. **First-hour pacing audit with a bot.** Simulate the first 60 minutes (Pace.spec style) so something affordable or unlockable arrives every 2 to 4 minutes, the first rank-up lands at a target time (suggest 40 to 60 minutes) and `slots_full` reads as "rank up for more" rather than a wall. Cost: low (analysis first). Risk: none.
4. **A guaranteed early "wow" cat.** By about minute 15 to 25, one guaranteed Rare-or-better arrival (for example the second bait), shown with the existing rare-moment VFX. Fits the "moment of joy" advice and gives a reason to stay; odds for random content stay shown and nothing is sold. Cost: low to medium. Risk: low.
5. **Cut non-play time in the first 90 seconds.** Check `loaded` to `first_move` on phones: the lighter phone setting (#1573), intro Skip (#1575), and streaming. Measure before changing (needs the #1888 funnel read). Cost: low to medium.
6. **Index silhouettes with "found in".** Unknown cats show a silhouette and where they live, so the first hour has a collecting target. Cost: low.
7. **End-of-session hook.** A calm card when leaving or at about 45 minutes: what is cooking (bait), offline pay, tomorrow's daily quests. No push, no countdown pressure. Mostly helps D1. Cost: low.

Not recommended: a longer tutorial, timed "limited" offers, anything that sells the bait wait or a skip, forced social asks.

## Issues opened from this list

See the comment on #1482 (lane list) for the numbers. Picks 1 to 4 were turned into issues; 5 waits on the #1888 data; 6 and 7 are held for later.

## Sources
- https://create.roblox.com/docs/production/game-design/onboarding
- https://rowatcher.com/news/your-first-90-seconds-are-destroying-roblox-retention
- https://rolearn.dev/guidance/first-week-retention-optimization
- Repo: docs/growth/key-stats.md, onboarding-funnel.md, comps.md, docs/design/cat-cafe/easy-start.md
