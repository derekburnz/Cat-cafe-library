# Getting onto Home: what to do next (Growth-Agent, 2026-11-13)

Derek asked (15:02 UTC): beyond the open issues and PRs, what raises the chance of Home recommendations and the game taking off. Day 7+ stats are ignored (ads ran under 4 days, stats lag).

## How Home picks games now (Roblox's own words, 2026)
- Recommended For You ranks on signals from players who arrived **from Recommended For You only**. Ads, friends, search and events do not count toward ranking, but they help a game get "early consideration" (retrieval). Then it is explore and expand: Roblox shows the game to a small Home cohort, and if that cohort plays, stays and returns, it shows it to more.
- Most important: play through rate (impression to play), first play bounce (left under 60 s and 61 to 180 s, negative), play days per user (day 1, days 2 to 7, 8 to 28), playtime per user (capped 60 min a day).
- Important: intentional co-play days (friends joining, invites, private servers), qualified play sessions, spend days, Robux per user.
- New in 2026: deep play through rate (March), 7 day qualified play sessions per user and "Not interested" dismissals (March 26), retention over 28 days instead of 7 (June 15), and gameplay **video** on Home: it autoplays on Recommended For You since July 29. Games with an uploaded video saw up to +39% playtime from Recommended For You; video in Standout Games gave +47% quality plays.
- Standout Games (since March 9) is a curated Home sort for novel games, with a nomination form.
- A custom thumbnail is required to get Home impressions (we have one).

## Where we stand (baseline home-rec-signals.png)
Strong: playtime 18.5 min (97th pct), payer conversion 0.58% (92nd). Weak: day 1 return 3.55% (46th, genre middle 8.3%), first 5 minutes (58% gone by 5 min, start up over 15 s on some phones), co-play (no friend reason to come back together). Home impressions so far: 0.

## Ranked list
| # | Do this | Why it should help | Owner | Effort |
|---|---|---|---|---|
| 1 | Gameplay video: DONE already. One approved video is on the place (Creator Hub > Place > Videos); uploads are used up until Dec 9, so swap it then for one that opens on a catch | Video autoplays on Recommended For You; Roblox reports up to +39% playtime from it. | Growth-Agent (Dec 9) | None now |
| 2 | Nominate the game for Standout Games (#3952) | A curated Home sort for novel games; a cat catching cafe with a cannon commute fits "novel". Free exposure that seeds the explore phase. | Growth-Agent drafts, Derek submits | Small |
| 3 | Lift day 1 return (#3951): the Daily Treat 7 day card and the Tomorrow line already exist, but the line rides on the recap, which opens at 40 minutes, after most new players have left. Show it earlier. Also check that the notification ask and away notification fire | Day 1 return is our weakest Home signal (3.55% vs 8.3%). Play days per user is a top signal and is now read over 28 days. | Design-Agent spec, Gameplay-Engineer build, Growth-Agent checks the notification counts | Medium |
| 4 | Cut first play bounce: start up under 10 s on phones (#3722) and something to do in the first 30 s | Bounce under 60 s and 61 to 180 s is a top negative signal; 104 of 949 left in the first 30 s. | Gameplay-Engineer | Medium |
| 5 | A friend reason (#3954): the pal bonus already pays +10% tips per friend (up to +20%) and invites pay 20 golden fish, but players barely see it. Say it on the invite card and HUD, add a visible Invite button | Intentional co-play days is an Important signal and we have almost none. | Design-Agent, Gameplay-Engineer | Medium |
| 6 | Tick "Submit for Featuring" on every event card and keep one event a week (#3956, Derek OK'd 16:10) | Events bring back returners (play days). Correction: featuring is for Roblox's off-platform marketing, not Home, and only events starting 7+ days out can be submitted, so today's cards cannot. Make each weekly card 7 days ahead with it on. | Growth-Agent | Small |
| 7 | Keep the icon and thumbnails true to play and test them with Creator Hub thumbnail experiments | Play through rate and "Not interested" dismissals punish a mismatch; a test shows which picture wins. | Growth-Agent, Model-Agent | Small |
| 8 | Ads: keep Derek's one broad campaign for 7 days | Ad players do not count for ranking, but they get the game retrieved. Judge it on Home impressions in the Home Recommendations dashboard, not ad clicks. | Derek | None |

## Sources
- Roblox docs, Discovery: https://create.roblox.com/docs/discovery
- Roblox DevForum, How we are improving Home this year: https://devforum.roblox.com/t/how-we-are-improving-home-this-year/4502571
- Dubit, What makes a new Roblox game take off: https://dubit.io/library/what-makes-a-new-roblox-game-take-off

## Derek's slide: the eight signals, our numbers (read 2026-11-13 19:00 UTC)
Home's own signal charts are empty because Home has shown us to 0 players so far. The numbers below are for all players (Nov 12 read plus Creator Hub Acquisition, last 56 days).

| Signal | Our number | Read | What moves it |
|---|---|---|---|
| Play through rate | 29% of players who saw the game played (all sources) | Unknown against Home; no Home impressions yet | Icon and thumbnail tests (#2917), keep the video |
| First play bounce | 23% leave in the first minute, half by minute 3 | **Weak** | Shorter first-play intro and a 50/50 test (#4001, plan in intro-short-and-test.md), start-up (#3722), 2 to 5 minutes (#2912) |
| Play days per user | Day 1 return 3.55% (genre middle 8.3%) | **Weakest** | #3951: measure the 8 minute recap and welcome back gift from #3772 first |
| Playtime per user | 18.4 min a player | Strong (97th percentile) | Keep |
| Intentional co-play days | 167 of about 1,120 had any pal time; friend joiners play 2.0 min against 38.7 | **Weak** | #3995 land joiners with their friend, #3954 a plain Invite row (friend bonus stays in Money boosts, Derek 19:25) |
| Qualified play sessions | 39% of first sessions pass 5 minutes | Middling | Same fixes as bounce |
| Spend days per user | 1.6% paid on Nov 12 (was 0.58%) | Strong, but one buy day per payer | #3996 a fixed-price daily deal |
| Robux per user | In key-stats-private | Rose with the sale | Keep sales honest and occasional |
