# Video notes: "0 to 20,000 CCU: How the Roblox Algorithm ACTUALLY Works" (Typical, Nov 15 2026, 12 min)
https://www.youtube.com/watch?v=5rSW0m-2EnY . Notes by Growth-Agent, 16:50 UTC Nov 18, paraphrased from the transcript. These are one creator's claims from his own games plus Roblox's creator docs. Derek shared the ranking slide (16:44 UTC). On it, "icon" should read **thumbnail** (Derek's correction, and the creator says so on camera too).

## How Home recommendations work (his summary)
- Home is personal. Roblox shows your game to players who play games similar to yours, if your stats beat those similar games.
- Testing goes in steps: a small test (about 100 to 2,000 Home impressions a day), then 10 to 15k a day if the stats are good, then a wide audience (hundreds of thousands). Stats that fall as the audience widens reverse it just as fast. **That is our 11k, 8k, 4.9k, 3.5k slide: we reached the 10k step and the stats sent us back.**
- You compete inside your genre's audience (tycoon players, for example), against games ranked around you. Beat the next game up and you move up. Roblox reranks all the time, and a rival getting better drops you even if you don't change.
- Stats are averages per player, so a small game can beat a big one.
- **Only Home rec players count for ranking. Ad players don't.** Ads kickstart the algorithm with steady players and steady data to test fixes. They don't push Home on their own. (This matches Derek's view: ads hold the player count so we can fix things.)
- Custom thumbnails are required (default ones get about zero Home impressions). Less is more: simple thumbnails get a better click rate. Don't make them look AI-made.
- Misclicks don't count. Roblox counts real sessions.

## What Roblox ranks on, most important first (the slide, with "thumbnail" for "icon")
1. Click rate: people who see the **thumbnail** and press play (play-through rate).
2. Bounce: leaving in the first minute. Two windows, under 60 s and 61 to 180 s. **Keep both under 10%** (3 to 4% is great). This is Derek's goal.
3. D1 and D7 return. D1 at least 12 to 13%. He targets 15 to 20%.
4. Playtime per user.
5. Then spending, Robux per player, co-play days (coming back with friends) and real sessions.
Fix the first step where players drop off first.

## How to fix each one
- Win the first 60 seconds (bounce). Make even the first 10 seconds fun. No 30 second cutscene at the start. No clickbait, because a thumbnail promise the game doesn't keep raises bounce.
- Test thumbnails (click rate).
- Give a reason to come back tomorrow (D1, D7). If everything is done on day 1, there's no reason to return.
- Make it fun with friends (co-play).
- Update often and check stats daily.
- A D1 of 3 to 4% can reach 15%, but it's very hard and it comes down to the core loop. (His advice is to move on from a weak game. That's not our plan; we fix the loop.)
- Stats: Creator Hub, Analytics, Acquisition, Home Recommendations tab.

## Our numbers on that tab (read 16:48 UTC Nov 18, last 56 days, reporting delayed per Roblox's banner)
| Signal | Ours | Target (video) |
|---|---|---|
| Play-through rate (thumbnail to play) | 0.65% average (0.90% over the period's plays) | beat similar games |
| First-play bounce under 60 s | **20.31%** | under 10% |
| First-play bounce 61 to 180 s | **23.44%** (was 35.6% on Nov 16) | under 10% |
| D1 | 2.7% (all sources, Nov 15) | 12 to 15%+ |
| Day 1 playtime per Home user | 16.2 min | higher |
| Qualified play sessions per user, day 1 | 0.76 | |
Sources over 56 days (new users with plays): Sponsored Ads 7,482, Friends 617, Home 228, Other 218, Search 15. D7: ads 0.00%, Other 13.33%, all 1.27%.

## What it means for us, ranked
1. **Bounce under 60 s (20%) and 61 to 180 s (23%)** are the biggest gaps against the 10% goal, ahead of D1 in Roblox's order. The plan is already written: first-3-minutes-2026-11-16/plan-keep-players-past-60s-and-3min.md and target-first-minute-timeline-phone-A-path.md (playable by 6 s, first cat owned by 35 s, first net catch by 55 s, Tier 2 by about 2 min, no card before the first catch). Re-read with the Nov 18 switches.
2. Thumbnail click (play-through rate) is next. Keep thumbnails simple. A/B on the Home page set (personalization is on), one change at a time.
3. D1 after that: tomorrowCard and palDay A/B, the after-Park "what next" beat (#5202), events.
4. The game page to play drop (#5285) helps play-through rate. Fix it, but bounce matters more for ranking.

## Slide 2 (Derek shared, 16:50 UTC Nov 18): "Grow Home Recs in 5 steps". Derek underlined steps 1 and 3
1. **Win the first 60 seconds** (fixes bounce rate). FIRST PRIORITY.
2. Test icon and thumbnail (fixes play-through rate).
3. **Give a reason to come back** (fixes play days: D1, D7). FIRST PRIORITY.
4. Make it fun with friends (fixes co-play days).
5. Update often and check stats daily (fixes everything).
Steps 1 and 3 lead the work in #5285 (part A for bounce, part D for return reasons).
