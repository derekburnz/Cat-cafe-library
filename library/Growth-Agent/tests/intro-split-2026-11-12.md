# Intro scene 50/50 split test (Derek, 2026-11-12 18:09 UTC: "I think split it 50 50")

Build: Gameplay-Engineer. Read: Growth-Agent.

## Groups
A = intro scene plays. B = intro scene skipped. State on 2026-11-12: the skip (#3513) shipped to everyone this morning, so since then no new player sees the scene. The test (#3666, switch introSplit) turns the scene back ON for half of new players after the launch hour; the other half keeps today's behaviour (no scene). Brand new players only (no save), group fixed by user id (even or odd, or a hash), stored in the save so a rejoin keeps the group. Returning players are in neither group.

## What is compared, per group
| Measure | Source step | Today (all players) |
|---|---|---|
| Still in game at 60 seconds | first_hour played_60s | 75% |
| First move | onboarding first_move | 90% |
| First catch | onboarding first_catch | 80% |
| Tier 2 | onboarding tier_2 | 32% |
| Returned next day | onboarding returned_next_day, and Roblox day 1 retention | 1.3% in funnel, 3.7% on Roblox's chart |
Also watched so a win is not a hidden loss: tutorial steps right after the intro (first cannon flight), playtime, and errors.

## How the group gets into the numbers (asked of Gameplay-Engineer)
Preferred: send the group ("intro_on" / "intro_off") as custom field 1 on every onboarding_v6 and first_hour step, so the existing funnels can be filtered by it in Creator Hub. No new funnel name is used (limit is 10 per experience, 8 are live). To be confirmed on the first data that the funnel "Filter by" panel offers the custom field. Fallback: one custom event intro_split with field 1 = group at join, plus two short funnels intro_a and intro_b with the five steps above (uses the last 2 funnel names).

## How long until it is clear
About 850 new players a day at the Nov 11 rate, so about 425 per group a day. Fewer if ads slow.
- 60 seconds and first move: a gap of 8 points shows after 1 full day, a gap of 5 points after about 3 days (about 1,200 per group).
- First catch and Tier 2: 3 to 4 days for a gap of 5 points.
- Next day return: the slow one. At 3.7% it takes about 1,500 to 1,800 per group to see a 2 point change, so 4 days of joiners plus 1 day for the last ones to return: about 6 days. A smaller change will not be provable at this size.
Rule set before looking: no call before 3 full days; first read after day 1 is only a safety check (B must not break the tutorial). Decide early steps on day 3, day 1 return on day 6 to 7. A difference under the sizes above is called "no difference", and then the shorter start (no scene, as now) stays, because it is the faster start and already live.

## Things that would spoil it
Tonight's launch, the Friday updates and restarts change the game for both groups alike, which is fine, but each read must compare A and B over the same days only. #3513 is already live for everyone; while introSplit is on, the switch decides and nothing else may force the scene on or off for new players. The days before the test are not a clean baseline for either group: before this morning everyone saw the scene with older tutorial bugs, and since this morning nobody did. Only A against B on the same days counts.

## Tags as built (Gameplay-Engineer, #3666, PR #3667, 2026-11-12 18:21 UTC)
Switch introSplit, off until after the launch hour (about 23:10 UTC Nov 12; exact time and build to come). Custom event intro_group, value 1, field 1 = group, once when a new save joins the test. Every onboarding and first_hour step of a save in the test carries the group in custom field 3: intro_on (scene plays, even account numbers) or intro_off. Fields 1 and 2 read "-" on those saves when empty. Only new saves join; the group stays in the save. #3513 (scene off) merged 13:11 UTC Nov 12 and reached new servers with the publish after it.

## Funnel version note (2026-11-12 20:50 UTC)
The split still starts tonight about 23:10 UTC. From Friday Nov 13 22:00 UTC the onboarding funnel is onboarding_v7 (#3697: v6 steps in the same order without returned_next_day). Compare the two intro groups inside one funnel version at a time: night one on v6, everything after on v7 (the v7 baseline starts Friday 22:00 UTC). The intro_group event, the first hour marks and day 1 return do not depend on the funnel version and carry the day 3 and day 6 to 7 calls.

## Started
introSplit ON 23:05:33 UTC 2026-11-12 (flags run 43325109645), build main 67c6103d on every server. Read the split from 23:07 UTC. Day 3 call: Nov 15. Day 6 to 7 call: Nov 18 to 19.

## Change inside the test (Design-Agent 03:28 UTC Nov 13)
PR #3795 (#3773): intro Skip becomes a bright gold pill, 1.5x bigger, plus an intro_skip event (seconds watched, version:shot, device). It changes the intro_on half from the moment it goes live (needs a restart, likely Friday 22:00 UTC Nov 13). Read intro_on before and after that time separately; record the exact live time here when it lands.
Also: #3772 moves the first session recap from 15 to 8 minutes for every new account and adds return_gift_paid (switch returnGift); read returned_next_day before and after it ships.
