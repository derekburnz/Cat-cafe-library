# Catch a Cat Cafe: go or no-go review

Growth, Nov 19 2026 (5:45 PM Toronto time). Private: this file holds money numbers and stays in the Library, not the repo.

## Verdict

**Not worth continuing the way it is being run today. Worth one clean two week test before deciding to stop for good. Decision day: Thu Dec 3.**

On today's numbers the answer would be no. The game does not hold players, Roblox has stopped showing it, and it earns about 2 cents for every dollar of ads. But these are ten day numbers, taken mostly from the cheapest ad traffic, on a game that took about 800 changes in the same week. They cannot tell a game that doesn't work from a game that was tested badly. Three days in the data (Nov 11 to 13) say the game can hold the right players for 18 to 21 minutes, which is above a typical Roblox game. That is enough to earn one fair test, and not more than one.

My guess is the test has about a one in three chance of clearing the bar. That is a judgment, not a measurement.

## What the numbers say (pictures 1 to 5)

All figures are from Creator Hub and Ads Manager, read Nov 19. Days are UTC (Creator Hub's own labels run one day earlier). "Typical" is the median simulation game on Roblox, from the Creator Hub benchmark tiles.

| | Us, Nov 15 to 18 | Typical | Top tenth |
|---|---|---|---|
| Come back next day (D1) | 2.7% | 7.9% | 14.9% |
| Come back a week later (D7) | about 0.2% | 0.7% | 2.4% |
| Minutes per player per day | 9.8 (7.7 on Nov 18) | 12.2 | 30.3 |
| Press play when Roblox shows it | 0.4% | 2.1% | 4.2% |
| Players who buy something | 0.33% | 0.37% | 1.8% |
| Robux per buyer | 24 | 61 | 258 |

1. **Players leave fast.** Of 100 new players, 53 are still there at 2 minutes, 25 at 5 minutes, 12 at 10 minutes and 3 at 30 minutes. About 3 come back the next day. Of roughly the first 1,000 players, 2 came back a week later.
2. **It is every device and every source.** D1 on Nov 18 was 3.1% on phones, 2.7% on tablets, 2.7% on PC and 1.3% on console. By source since launch: ads 3.5%, friends 4.9%, Home 7.9% (only 232 players, so that one is rough). PC players stay longer per day (16 to 19 minutes against 6 to 7 on phones) but they do not come back more.
3. **Roblox pulled the game from Home.** Home impressions went 10,962, 8,189, 4,619, 3,405, 637 from Nov 14 to 18. About 1 in 100 people shown the game pressed play, against 2 in 100 for a typical game. Home is how Roblox games grow without paying, and we have lost it for now.
4. **The game only has players while ads run.** 88% of all new players came from paid ads (93% on Nov 18). Returning players are about 85 a day. At 5:24 PM Toronto time today there were 2 people in the game.
5. **Money.** Ads so far: $268.59 cash plus $155.30 ad credit, about $424, for about 9,500 players. Earned: 2,313 Robux, worth about $9 at Roblox's payout rate of $0.0038, and Roblox only pays out from 30,000 Robux. An ad player costs about 4.5 cents and a new player earns about 0.08 cents. Ads cannot pay for themselves at any retention this game could reach soon. They are only useful as a way to buy test players.
6. **Which ads bought which players.** Minutes played per ad player: Nov 11 Engagement campaign 16.4 (6.3 cents a player), Nov 11 Plays 18+ 9.0 (3.1 cents), Nov 14 Plays all ages 6.2 (2.4 cents), Nov 16 Plays 18+ 6.0 (4.4 cents). The cheapest players leave soonest.

## Why I am not calling it dead today

- **Nov 11 to 13 was a decent game.** With about 1,000 new ad players a day, players stayed 18 to 21 minutes (typical is 12.2) and D1 reached 5.1% and 6.5%. On Nov 14 playtime dropped to 11.7 minutes in a single day and D1 slid to 2.7%. Two things happened that day: the cheaper all ages Plays campaign started, and about 150 changes merged into the game. I can't tell which one did it. That is the core problem with how we work: nobody can.
- **The players who do return like it.** Returning players' sessions run 16 to 35 minutes. Likes are 84%.
- **It runs fine.** No crashes, 60 frames a second, memory normal.
- **Buying is near typical** (0.33% against 0.37%), with almost no work put into the store.

## Why it may still be a no

- D7 is close to zero. Even on the good days nobody stayed a week. Nothing in the game today gives a reason to come back tomorrow (Design's problem 4).
- D1 is low even for friends and PC players, who are the easiest audience. So it is not only the ad audience or touch controls.
- 95 of 100 players never reach Tier 4, so most of the game's 105 systems and 10 areas are unseen. More content will not move any number above.
- Design's audit says the first minute does not match the name: a game called Catch a Cat Cafe makes a new player wait and read before they catch anything.

## The test (Nov 20 to Dec 3)

**Stop now**
1. Stop the Plays ads. If you want steady test traffic, keep one small Engagement campaign at the same budget every day and do not change it during the test. The point is a steady audience, not volume.
2. Stop the flood. About 800 pull requests merged in the last 7 days. For the test, ship only the three fixes below, then freeze the game for a full week so one week's numbers belong to one version. Design's holdout group (#5499) does the same job in code.
3. Stop new content: no new areas, tiers, cats or events beyond Christmas.

**Fix only these three, by Sun Nov 22**
1. A cat in the first 20 seconds (#5498). Half the players are gone in 2 minutes.
2. A missed catch on touch never costs the cat or a wait (#5500, with #5496 and #5497). 86% of players are on touch and they lose 30 to 36% at the first Park catch against 12% on PC.
3. A reason to come back tomorrow that the player sees before leaving (the tomorrow board, then the Christmas advent calendar #5502 from Dec 1).

**Clean week: Mon Nov 23 to Sun Nov 29. Read D1 and playtime on Nov 30, D7 on Dec 3.**

## What would change the verdict

Measured as the clean week's average, all new players:

| | Now | Keep going | Stop |
|---|---|---|---|
| Come back next day | 2.7% | 6% or more | under 4% |
| Minutes per player | 7.7 to 9.8 | 12 or more | under 9 |
| Still playing at 5 minutes | 25% | 35% or more | under 28% |
| Come back a week later | 0.2% | 1% or more | still near zero |

- **Keep going** if next day and minutes both clear the line. Then the next goal is typical (7.9% next day) and winning Home back, and ads stay small until Home returns.
- **Stop** if next day is still under 4% and minutes under 9 after a clean week on a steady audience. At that point the game itself is the problem and more tuning won't fix it. The tools carry over to a next game: the build pipeline, the funnels, the story video kit and the lessons on first minute and touch.
- **In between:** one more two week round, only if both numbers moved at least halfway to the line. No third round.
- A bonus sign either way is Home. If Roblox starts showing the game again without more ad money, that is the strongest signal there is.

## What I'm unsure about

- The benchmark tiles in Creator Hub were lagging today, and the D7 tile's marker did not match its numbers. I used the printed medians.
- D7 rests on very few early players (about 1,000) from the first days.
- Ads Manager reporting lags a day or two, so spend is slightly understated. Campaign minutes are Roblox's attributed hours divided by plays.
- Home's 7.9% next day return is 232 players.
- I can't separate the Nov 14 ad change from the Nov 14 game changes. The clean week is how we find out.

Sources: Creator Hub analytics (retention, engagement, monetization, acquisition), Ads Manager last 28 days, funnels onboarding_v9 and playtime_v1, Design's audit in Design-Agent/game-audit-2026-11-19/, Roblox Developer Exchange page (create.roblox.com/docs/production/monetization/developer-exchange). Charts: src/charts.py.
