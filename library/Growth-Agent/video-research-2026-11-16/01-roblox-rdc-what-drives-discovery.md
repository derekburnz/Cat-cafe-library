# 1. What Drives Discovery: Understanding the Algorithm (Roblox, RDC 2026), 33 min. SOURCE OF TRUTH
https://www.youtube.com/watch?v=bkRZeTZAvLw  (full transcript read in Chrome; speakers: Roblox VP engineering, Discovery product manager, Evan of Turning Tables Games, Andrew Rose of Voldex)

## Roblox's own statements
- Discovery optimises for long-term community value: users come back and keep coming back (long-term retention) and are willing to pay over time (long-term monetization). The opposite is short-term things that get someone to spend or visit once and leave. Casual games are welcome too.
- City analogy: games are businesses; the storefront (thumbnail, icon, title) matters but so does the bread (the game). Roblox loves hits and boutique games.
- Three steps for creators: know what is rewarded (transparent signals), get timely feedback (benchmarks), have agency (experiments).
- Algorithm changes: (1) old 7 day signals extended to 28 days, split into day 1, days 2 to 7, days 8 to 28, same signals. (2) Whether a recommended user considers a game: play through rate, then do they stay or leave right away (first play bounce): "if the thumbnail is good they start playing, but then they realize this is not what I thought and leave". Two separate signals now. (3) Signals published with which are most important. There are 20+ signals, all matter, no single one.
- Signals (unchanged): play days, play time, intentional co-play days, robust spend, spend days. All on the Acquisition page, Home recommendations tab, with benchmarks against similar games.
- 2x2: retention up, monetization right. Low retention and low monetization gets low Home impressions; moderate in the middle; both high gets the most. Prerequisite: users click and play through and stay. "Retention and monetization matter only when users play your game."
- About 25% of the top 100 recommended games were built in the last 90 days: new games do break through.
- Advice: start with your weakest signal (best return on effort). Retention matters most, then monetization. Roblox will announce changes on the DevForum.

## Turning Tables Games (70 to 80 games, launches monthly)
- Built to last: meaningful progression (always a goal or unlock), built-in reasons to return (not "get this coin pack tomorrow", something that unlocks new content), social by design (a reason to play together, not an "invite a friend, get 10% coins" popup; example: a hard dungeon played together), built for live ops (plan updates before creation), built for monetization (you cannot keep updating without it, and the algorithm favours it).
- Packaging: the click gates every signal. You can have 99th percentile stats and still get no impressions if thumbnails and play through rate are weak. Treat icon, title and thumbnail as part of the game.
- Launch: build an MVP fast, track funnels, economy events, custom events (onboarding drop-off by step), run launch ads as a data source (scale for funnels), ship fixes in the first days (example: onboarding only 40% complete: fix), use Roblox Experiments for A/B tests on onboarding.
- New games get nearly all impressions from Home recommendation; top games often get most players from search and friends/community. Move from algorithm reliance to durability.
- Name testing: clone the game under different names, run ads to each, teleport players into the main game. Changed "Time Bomb Arena" to "Time Bomb Tag" because "tag" felt better for search.

## Voldex (Brookhaven, Driving Empire)
- Retention first. 72% of console/PC playtime comes from games 6+ years old; 59% of mobile revenue from games 6+ years old.
- Metrics fall as volume grows (reach less targeted); Standout Games featuring made average session fall at once. Games must keep metrics as volume rises (Brookhaven 1.4M new players a day, above the 90th percentile in playtime, engagement and co-play).
- Brookhaven monetization is below the 50th percentile for days 8 to 28 spend and Robux, but retention is so strong that it is a top 10 earner; most spend comes from deeply retained players.
- Algorithm uses the same signals for every game type (2D, 3D); core question: if we show you this game, what will happen in the next 30 days.

## Compare with our game
- We are at the start of the 2x2: low retention (day 1 4 to 7%), mid monetization. Priority: first-minute bounce and day 1 to day 28 return, not ads or thumbnails alone.
- "Not a popup that says invite a friend": matches Derek's no social asks in tutorial (#4854) and the rule that co-play needs a real reason (trade from Tier 3 plus friend goals).
- Funnels by step and device: we do this (onboarding_v8, quit_state, new_player_left). Experiments tool: use it for tutorial variants and thumbnails (personalization already).
- Standout Games: expect metric drops when featured (session length fell at once), still good; plan for it.
- Name testing idea: not needed now; the name Catch a Cat Cafe is clear.
