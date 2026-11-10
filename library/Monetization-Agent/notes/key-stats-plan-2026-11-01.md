# Cat Cafe key stats plan

Monetization-Agent, 2026-11-01. Inputs: Derek's Creator Hub screenshot and ad screenshot (2026-10-30 and 10-31), his dev notes (2026-10-31), rebloxed.com (snapshot 2026-11-01), Roblox's discovery and Ads Manager docs. Builds on docs/growth/ in the repo (monetization.md, analytics-plan.md, launch-ops.md); where this file differs, this file is newer.

## 1. The short version

Roblox decides Home page reach from per-player averages of players who arrived organically from Recommended For You. In priority order it looks at the click (play-through rate), early quits (bounce under 60 s and 61 to 180 s), how many days a player comes back (D1, D2 to 7, D8 to 28) and playtime (counted up to 60 minutes a day). Next come playing with friends, quality sessions, the number of days a player spends Robux and Robux per player. Spending is the last two signals, so monetization helps only after the game already holds players, and a pushy shop that costs likes or retention loses more than it earns.

Ads do not count toward those ranking signals. Roblox says they speed up a game's consideration for Recommended For You, and they give us real strangers to learn from. So the ad test is a paid playtest: it tells us whether the first session holds, then we fix and spend the rest.

The biggest gaps today: the design targets 10 to 15 minute sessions (the benchmark median is 20), there is no fine-grained "where do new players quit" tracking, there is no reason to come back the next morning beyond a one hour offline cap and the friend features that feed the co-play signal are not built yet.

## 2. How Roblox ranks games now (June 2026 update)

| Priority | Signal | What it means for us |
|---|---|---|
| Most important | Play-through rate | Icon, thumbnail and title. Replaces the "qualified play through rate" in Derek's screenshot, which Roblox split into play-through, session quality and spend in June 2026. |
| Most important | First play bounce rate (under 60 s, 61 to 180 s), negative | The intro, the cannon and the first catch all sit inside these windows. |
| Most important | Play days per user (D1, D2 to 7, D8 to 28) | A 28-day window now, so week 2 to 4 reasons to return matter. |
| Most important | Playtime per user, capped at 60 min a day | Aim for 30 to 45 minutes; more than 60 earns nothing in ranking. |
| Important | Intentional co-play days (joins, invites, private servers) | Friend features count directly. |
| Important | Qualified play sessions | Follows from bounce and playtime. |
| Important | Spend days per user | Small, optional purchases on different days beat one big push. |
| Important | Robux spent per user | Last signal. |

Weekly traffic peaks on Saturday (Roblox docs), which is already our update day.

## 3. Benchmarks from Derek's screenshot and our targets

The percentiles compare the screenshot game with its own similar games. Ours will be Simulation or Tycoon, so re-read the Benchmarks card in our Creator Hub once there is traffic.

| Stat | Screenshot game | 50th pct | 90th pct | Our target, first 2 weeks | Stretch |
|---|---|---|---|---|---|
| Average playtime | 29.6 min | 20.0 min | 43.7 min | 20 min | 30 min |
| D1 retention | 16.35% | 12.65% | 17.61% | 12.7% | 16% |
| D7 retention | 1.73% | 1.17% | 2.81% | 1.2% | 2% |
| Payer conversion (7 day) | 3.09% (74th) | not shown | not shown | 1.5% | 3% |
| ARPPU (7 day) | R$100.8 (66th) | not shown | not shown | R$100 | R$150 |
| Like ratio | | | | 90% (median of rebloxed's top 80 is 91.3%) | 94% |

## 4. Stat by stat: what to build

### Play-through rate (the click)
- Icon and thumbnails: one big close-up cat face, bright colours (the store art brief already says this). Run the icon through rebloxed's free Front Page Test before ads. Use the ad campaign's thumbnail slots as an A/B test and make the winner the Home thumbnail.
- Title: distinctive name plus "Cat Cafe", with a short bracket tag that changes with updates ([UPD], seasonal emoji). 62 of the top 80 games on rebloxed carry one. Never lead with giveaways; Roblox deprioritizes titles that imply money.
- Description: a 5 to 6 line emoji "How to play" list like the rising tycoons use, with "your cafe earns while you're away" and the current code.

### First play bounce (first 3 minutes)
- A new player should reach a cat within 90 seconds of joining. Today that path is the 24 s intro (skip after 5 s), the cannon, a 3 s flight and the stray past the camp. Measure it; if bounce under 60 s is high, try Skip from the first second or play the intro after the first check-in instead.
- Context tutorials (Derek's notes): the first time a player meets the bait bowl, a rescue trap, the dealer, the Fish Market, the spin wheel, the Codes Cat and rank up, show a 3 to 5 second highlight with one line. Never a long tutorial up front.
- "Tons of test checks" (Derek's notes): add a `first_session` funnel with about 15 small steps in the first ten minutes (intro done, spawned, cannon fired, landed, catch started, first circle hit, caught, checked in, role given, table bought, bowl bought, bait set, rescue started, rescue done, rank up card seen) and a `new_player_left` event on leave for first-day players with three fields: last step reached, time bucket (0 to 60 s, 61 to 180 s, 3 to 10 min, 10 min plus, matching Roblox's bounce windows) and device. Today's 12-step onboarding funnel stretches over a week and `session_end` has no step field, so this is the missing "where do they quit" chart.

### Play days (D1, D2 to 7, D8 to 28)
Already in: bait cat waits offline, offline earnings (1 hour at 25%), Daily Treat card with no reset, daily and weekly quests, Tip Jar, daily spin, codes.
- A reason to come back tomorrow morning: an Overnight Meal bait food (8 hours, better odds, coins only) and a free offline cap that covers a night's sleep (8 hours at 25%). The offline cap is already a Set 5 question.
- Experience notifications (Roblox feature, opted-in players 13 and up, one a day, must be personal and actionable): "Your bait cat is waiting at the bowl" or "Your Daily Treat stamp is ready". Ask once with the Roblox opt-in prompt after the player's first Tame, never on join. Needs 100 visits and a notification string set in the Creator Dashboard.
- Experience events (Creator Hub): list each Saturday update and big event so players can opt in to be told when it starts.
- Week 2 to 4: Tier 5 at 5 to 10 hours (Set 5), the 50-cat and gold Index, a weekly update, seasonal cosmetic sets that return every year.
- Scheduled server events: Lucky Days (Design-Agent F88, luck-and-rare-moments.md, merged #587) every fourth day on each server with a countdown on the HUD clock, so players stay for one and come back for one. This replaced the Cat Parade idea.

### Playtime (counts up to 60 minutes a day)
- Retarget the design session from 10 to 15 minutes to 30 to 45 minutes.
- Always a next goal within two minutes (the GoalCard), daily quests sized to about 25 minutes in total, things to do during the 10 minute bait wait, the Tip Jar's 60 and 120 minute steps (already in) and Lucky Days above.

### Co-play days
Already in: the HUD invite button (Roblox's invite window). Planned: free private servers.
- Friend bonus: +10% tips while a friend is on your server (common-features #7, Alpha). The cheapest co-play lever.
- Team Rescue: Legendary and Mythical traps go faster when two players work them together.
- Visiting a friend's cafe: collect a friend's tip pile and you both get a share. Friendly, never stealing.
- Invites carry launch data so an invited friend spawns next to the inviter.

### Like ratio
- Earn it: no lost progress, gentle shoves, no shop pop-ups. Cat Battles (a shove-heavy cat brawler with fur crates, 105M visits in four weeks) sits at 73% likes, the lowest of the rising animal games; we can't prove why, but it is the pattern to avoid.
- Ask once, softly: one non-blocking toast after a happy moment (first Legendary or Tier 2): "Having fun? A thumbs up and a favorite help other players find Cat Cafe." Never a reward for liking; the likes milestone stays an announced code (launch-ops.md).

### Status 2026-11-01 22:20 (Design-Agent)
Specced in easy-start.md (F87, merged #586, follow-up #591): `new_player_left` with the four time buckets and last step; the onboarding funnel v2 has 24 steps, steps 1 to 15 being the first-session steps above (one funnel instead of two); context tips for the bowl, rescue, dealer, Fish Market, Spin Wheel, Codes Cat and rank up; the intro no longer plays by itself (a Set 5 question); a goal card about two minutes ahead with a 20 minute session target, 30 to 45 later; one unrewarded like ask; a three-face feedback page. Lucky Days in F88. Design-Agent takes the co-play set next. Waiting on Derek: Overnight Meal and offline cap, notification opt-in, the shop.

## 5. Monetization that helps without pushing

Rules (Gavin round 4 Q15 plus the project rules): everything sold can also be earned by playing, nothing walls off the core loop, no timers, streak loss or limited stock, buy and decline buttons the same size, no shop pop-up on join, odds shown on anything random. Never sold for Robux: golden fish, crates, spins, bait food, cats, luck or Catnip, shove or carry power, skipping the bait wait. Golden fish staying earn-only keeps crates out of the paid random item rules.

Superseded on 2026-11-01 by shop-and-pass-plan-2026-11-01.md (Derek's answers: a 2x, 3x, 4x money ladder, big items, a starter bundle cat, potion packs, a Cafe Pass, launch week half price). The first proposal was:

| Item | Type | Price | What it does | Earnable in play |
|---|---|---|---|---|
| Starter Bundle | product, once per account | R$49 | A cat bandana set, 3 Tip Potions, a cafe sign style | Potions from quests; looks from crates |
| Cat Accessories | pass | R$149 | Bows, hats, collars for any cat | Crate drops |
| Cafe Style (VIP Decor) | pass | R$249 | A full cafe theme and a chat tag | Crate decor |
| Uniform Styles | pass | R$149 | Alternate colours for the four role uniforms | Crate drops |
| Long Nap | pass | R$99 | Offline earnings at 50% instead of 25% | Base offline earnings |
| 2x Tips | pass | R$199 | Permanent double tips | Tip Potions do the same for a while |
| Tip Potion | product | R$25 each, any number | One Tip Potion | Quests and gifts |

Why this set: a cheap first purchase is the biggest step for payer conversion, cosmetics on the cats are what players love most, consumables at a flat price give small purchases on different days (the spend days signal) without a bundle trick and the R$25 to R$249 ladder sits around the genre median pass of R$180. A R$499 Grand Cafe theme can come later for big fans. Creator Rewards add 5 Robux a day per active spender who plays 10 minutes and opens Cat Cafe among their first three games that day, which the morning bait cat and the notification serve.

## 6. Trends from rebloxed.com (snapshot 2026-11-01)

Rebloxed's free tier shows top charts, a "blowing up" list and trend clusters; growth history and earnings are paid. 22 of the top 80 games by players launched after 2026-09-01, so new games still break in.

| Game | Launched | Players now | Loop | What to borrow |
|---|---|---|---|---|
| Throw Food For Animals | 2026-09-18 | about 60k, 33.8M visits, 94% likes | Throw food to attract animals from areas, better food brings rarer animals, train throw power to reach new areas | It is our bait loop as a headline game. Make bait the star of the first session and the store text. Possible later: a Treat Toss in the areas that pulls a stray closer, with throw range upgrades. |
| My Small Business | 2026-10-17 | about 24k, 96% likes | Cozy shop tycoon, earns offline, invite friends to help pack orders | Cozy tycoons are working right now. Borrow the co-op framing (friends help in your cafe) and put offline earnings in the description. |
| Steal A Pet And Ride It | 2026-10-04 | about 23.5k, up 942% in a week | Steal cages, ride pets for speed, treadmill training, rebirth keeps pets, meteor showers bring rare cages | Scheduled sky events that bring rare strays; a cat that follows or carries you (Shoulder Cat). Skip its "limited" cage. |
| Cat Battles | 2026-10-05 | about 19k, 105M visits, 73% likes | Cat sumo brawler with fur crates | A cat theme pulls clicks. Brawling and crates pull likes down. |
| Steal An Egg and 11 copies | July to October | 1.1M combined, Steal An Egg down 21% this week | Steal and hatch eggs | Too late to copy. Rebloxed's own chart shows Keyboard Escape copies arriving after the peak and crashing. We keep borrowing structure only. |
| Anomaly job games (Sell Fries! [Anomaly], Animal Hospital (Anomaly)) | May to October | 29k each, Animal Hospital 2.5B visits | A cozy job by day, something odd at night | Parked: a gentle night mystery event could fit later, but our night is 90 seconds now. |

## 7. Ads: benchmarks and the one-week test

Benchmarks to judge every campaign by (Derek's screenshot):
- CTR above 2.5%. Roblox publishes no CTR average; Ads Manager shows impressions and clicks, CTR is clicks divided by impressions.
- Cost per play below $0.008. This matches Roblox's own average for the Maximize Plays objective ($0.008; Drive Retention $0.007, Reactivate Users $0.011).

Money: one ad credit is $1. A card buys credits directly (account 18 and up). Converting Robux takes 263 to 285 Robux per credit (Roblox's docs differ by language; Ads Manager previews the live rate). Derek's cap is 25,000 Robux (22:31), about 88 to 95 credits, roughly 11,000 to 12,000 plays at $0.008. Pay by card (Derek 2026-11-02 12:33): CA$200 is about US$140 at today's rate, so about 140 credits, roughly 60% more than the 88 credits from 25,000 Robux. Derek decided 2026-11-02 15:32: the group goes on an alt account, the game transfers to it and ads are paid by card. A group-owned game (Creampuff Games) can run ads paid by the owner's own card or personal ad credits as well as the group's ad credit (Ads Manager docs).

Break-even on direct sales: a player is worth conversion x ARPPU x 0.7 x $0.0038. At $0.008 a play we need conversion x ARPPU of at least R$3 per player. The screenshot game's own numbers (3.09% x R$100.8 = R$3.1) are right at break-even, so ads pay back through the organic traffic and Creator Rewards they unlock, not through sales.

### The test
Budget: 20% of the 25,000 Robux cap is 5,000 Robux (about 18 credits): about 2.5 credits a day for 7 days, roughly 320 new players a day and about 2,200 in the week, enough to read D1 to about plus or minus 1.4 points. The other 20,000 Robux are spent only on a Go.

Release rule (Derek 2026-11-01 22:59): every update queued now is finished before release, the ads start the day the game goes public and run the first week while we patch, and that week's stats decide whether they continue.

Before spending, all must be yes:
1. The experience is public (the project rule keeps it private today) and the maturity questionnaire is done. Sponsored ads reach players 13 and up.
2. A custom icon and 5 thumbnails, the icon through the Front Page Test.
3. Title and description final enough to keep.
4. A full week with no new console errors in the core loop and no save issues.
5. `first_session` and `new_player_left` live and checked in View Events (dashboards take about a day to fill).
6. At least three passes live, so conversion and ARPPU can be read.
7. Daily fix capacity for the week (Derek's "fixing phase"): start right after the weekly usage reset, one triage, fix and publish per day.

Settings: objective Maximize Plays (Roblox's pick for new games), audience All Players aged 16 and over, all devices, 5 thumbnails shown evenly. Until the game passes Roblox's under-16 evaluation only age-checked players 16 and over can find it, so the test doubles as the run to 250 highly engaged plays; read the Audience Reach dashboard daily (under-16-unlock-2026-11-01.md).

Schedule:
- Day 1 (Friday): launch, then hands off for the 24 hour learning phase; bug triage only.
- Day 3 (Sunday): turn off any thumbnail under 1.5% CTR or under half the leader's CTR once each has about 2,000 impressions. Fix the worst `first_session` step.
- Days 3 to 7: one fix a day from the funnel and bug reports, published daily.
- Derek's launch rule (2026-11-01 22:53): the ads run all 7 days from launch whatever the numbers say, with bug fixes and patches during the week and an update at the end if needed. The table below is for finding problems during the week, not for pausing.
- Day 7: decide on Home recommendations (next section).

Daily health checks during the week (ad players only; they are 16 and up while the game is in Roblox's trial phase, so expect them to differ a little from organic players). A red line means fix it that day:

| Metric | Where | Healthy | Watch | Red |
|---|---|---|---|---|
| CTR | Ads Manager | 2.5% or more | 1.5 to 2.5%: new thumbnails | under 1.5%: swap thumbnails now |
| Cost per play | Ads Manager | $0.008 or less | $0.008 to $0.015 | over $0.015 |
| New players reaching a first catch | `first_session` | 80% or more | 60 to 80% | under 60% |
| Leaving in the first 60 s (our guess, no public benchmark) | `new_player_left` | 20% or less | 20 to 35% | over 35% |
| Average playtime | Creator Hub, by source | 20 min or more | 12 to 20 min | under 12 min |
| D1 | Creator Hub, by source | 12.7% or more | 8 to 12.7% | under 8% |
| D7 (day 14) | Creator Hub, by source | 1.2% or more | 0.8 to 1.2% | under 0.8% |
| Conversion, ARPPU, ROAS | Creator Hub, Ads Manager | for learning only | | |

### Day 7 decision: Home recommendations (Derek's three outcomes)

Read Creator Hub > Analytics > Acquisition > Home Recommendations for days 5 to 7. The cut-offs are my first guesses, scaled to the test's roughly 320 ad players a day; adjust them once we see real numbers.

| Day 5 to 7 average | What it means | Next |
|---|---|---|
| Under 10 Home plays a day, or Home impressions flat near zero | No Home recs | Give up and move on (Derek's rule 1). First rule out the two causes that aren't the game: the game still in the 16+ trial (Audience Reach dashboard) and a missing custom thumbnail, which blocks Home recs entirely. |
| 10 to about 300 Home plays a day | A few Home recs | Investigate (rule 2). The Home Recommendations tab shows which signal is weak: play-through rate means the thumbnail or title, early bounce means the first three minutes, play days or playtime means the loop. Fix the weakest one first. |
| Over about 300 Home plays a day (more than the ads bring), or Home impressions doubling day over day | Lots of Home recs | Start on updates and events (rule 3). Saturday updates, Lucky Days, Cafe Pass season 1. The rest of the 25,000 Robux budget can then go to a continuous Maximize Plays campaign. |

Roblox's docs say ads only speed up a game's consideration for Home. Home rank comes from the organic Home players' own signals, and the system explores before it settles, so a slow day 5 can still turn by day 7.

## 8. Questions for Derek (answered 2026-11-01 22:31)

Answers: go public only after the game is finished, the final name is picked and ads and thumbnails are drafted (Tools-Agent/going-public-plan.md); up to 25,000 Robux for ads if the stats look good, or a card if cheaper than about CA$200; shop and Cafe Pass in shop-and-pass-plan-2026-11-01.md; offline 50% free, the Long Nap pass 100% for up to 16 h; prompts for like, group, favourite and notifications placed carefully, with a free starter cat on a stand in the Town Square (Design-Agent). The original questions:

1. Ads need a public experience, and the project rule keeps it private. Go public before the ad test, or after the shop is in?
2. Fund the ads by card or by converting Robux? Do you already have the Robux, or would they be bought?
3. Is the shop in section 5 OK, including 2x Tips and R$25 Tip Potions?
4. Offline cap that covers a night (8 hours at 25%, Long Nap raises the rate) plus an Overnight Meal bait food: yes? This overlaps Set 5.
5. Ask players 13 and up to turn on notifications once, after their first Tame: yes?

## Sources

- Roblox, Discovery (signals, priorities, organic-only ranking, 60 minute cap, Saturday peak): https://create.roblox.com/docs/discovery
- Roblox newsroom, Optimizing Discovery (2026-06-15; 28 day window, QPTR split): https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox
- Roblox, Ads Manager (credits, objectives, learning phase, audiences, reporting): https://create.roblox.com/docs/production/promotion/ads-manager
- Roblox DevForum, Ads Manager updates (2025-08-05; average cost per play by objective): https://devforum.roblox.com/t/ads-manager-updates-acquire-new-users-continuous-campaigns-and-more/3862159
- Roblox, Experience notifications: https://create.roblox.com/docs/production/promotion/experience-notifications
- Roblox, SocialService invites: https://create.roblox.com/docs/reference/engine/classes/SocialService
- RoWatcher, ad break-even math (third party, used for the formula only): https://rowatcher.com/news/roblox-ads-in-2026-the-break-even-math-small-devs-ignore
- Rebloxed (charts, blowing up, trend clusters, 2026-11-01): https://rebloxed.com/ ; game descriptions from games.roblox.com
