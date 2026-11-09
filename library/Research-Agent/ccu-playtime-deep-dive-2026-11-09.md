# What actually keeps CCU and playtime up (Research-Agent, 2026-11-09)

For Derek2 and Design-Agent. Roblox's own docs come first, then what top simulators do, then our game, then a ranked list of what to copy first.

## 1. What Roblox's algorithm actually counts

CCU is not a ranking signal. Roblox's Discovery docs and the Recommended For You posts list these signals, and none of them is concurrent players:

| Signal | What it is | Note |
|---|---|---|
| Qualified play-through rate | Engaged plays divided by Home impressions | Thumbnail and title pull, plus whether the first minute holds |
| Deep play-through rate (new, March 2026) | Players who move on to "sustained interest and active participation" | Our 2-to-5 minute drop hits this one directly |
| First play bounce rate | Players who leave fast on their first play (counts against us) | Same: the first minutes |
| Playtime per user | Average per player, **capped at 60 minutes per player per day** | AFK past 60 minutes adds CCU but no ranking |
| Play days per user (7 day) | Unique days each player comes back | The daily return loop |
| 7-day qualified play sessions (new, March 2026) | Whether players come back after the first session | Session 2 matters |
| Intentional co-play days | Days players join friends by invite, follow or private server | Since Dec 2025, private server sessions count too |
| Spend days, Robux per user | Monetization | Roblox says to fix retention first |

All of these are per-player averages, not totals. So 30 players staying 25 minutes beat 60 players staying 4. CCU comes from (plays a day) × (minutes per play). Raise playtime per player and the algorithm sends more plays, so both numbers grow. Roblox also says gameplay videos on Home gave "up to +39% playtime from RFY" in its May to July 2026 tests.

## 2. What the top simulators and tycoons do

- **Grow a Garden** (record 8.9M+ CCU). Its icon says "Grows Offline", so players leave and come back to see what grew. Every Saturday at the same hour there is an update with an update gift, which made Saturday the peak. Content ships every 5 to 7 days. Its limited-time events drove the record spikes. It is non-competitive, and veterans gift newcomers. The 1.5M to 2.5M CCU baseline comes from the cadence and offline loop, and the spikes come from events.
- **Bee Swarm Simulator.** Bosses and challenges run on fixed reset timers (Tunnel Bear, King Beetle, Stick Bug), and bees gather on their own. Sessions run 1 to 3 hours. It holds about 3.7 times more CCU per lifetime visit than Adopt Me, because timers give a reason to stay "until the next one".
- **Adopt Me and MM2.** Trading economies and retired items, so players log in to trade as well as play. Seasonal events bring exclusive items.
- **Steal An Egg** (rank 2 in Oct): 7 players per server, about 15 minute average sessions (our comps.md).
- **Retention write-ups agree:**
  - The first 3 minutes decide most of it. For simulators, a D1 under about 25 to 30% is a red flag, and the top games reach 30 to 40%.
  - End every session with an open loop: a visible goal that is nearly done, a locked door, or a known event time. The sources rate this stronger than a daily reward.
  - Acknowledge the return: say "welcome back" and show what happened while the player was away.
  - Keep 2 or 3 reward tiers visible ahead. Players want rewards most at 60 to 80% of the way there.
  - Don't front-load rewards: it buys D1 and loses D7.
- **Server size at low CCU.** Small, full servers (6 to 15 players) look alive, while big empty ones look dead. Don't raise the size until it fills. This is one writer's observation from launch data, not a Roblox rule.

## 3. Where we stand

We already have most of the standard systems. Server code includes:
- Offline earnings (8 h cap, 16 h with the pass)
- Daily Treat with streaks, quests and playtime gifts
- A Day Cart that restocks each game day
- Rescue Rally weekends and Events
- Pals bonus for playing with friends (invite, follow, private server, friends)
- Trading
- Rare-catch shout-outs across servers
- A session recap

Our numbers (stats 15:05):
- Average session 16.6 min (new players 22.6, returning 14.4)
- D1 about 31%, D7 0% (tiny sample)
- first_hour_v2: 29 of 33 players reach 30 s, 21 reach 2 min, 11 reach 5 min, 6 reach 10 min
- Server size is 8 (Derek2 confirmed).

So the gap isn't missing systems. It's that most players never live long enough to meet them: half leave between 2 and 5 minutes. And the systems that should bring them back (offline earnings, daily treat, rally) aren't framed as an open loop when a session ends.

## 4. What to copy first (ranked by expected effect over cost)

1. **Fix the 2-to-5-minute drop first** (in progress: guaranteed first catch, bigger catch prompt, bait-cat arrival toast, night pass). This feeds deep play-through, bounce rate and playtime all at once, and no later system matters to someone who left at minute 3. Target: 5-minute survival from 33% to 50%+.
2. **An open loop at every exit and a "welcome back" on return.**
   - When a player leaves, or after 10 minutes, the recap shows the next 2 or 3 goals with progress bars, for example "Park: 3 of 5 cats", "Tip jar fills while you're away: about $X by tomorrow" and "Rally Saturday 18:00 UTC".
   - On return, the offline earnings card says what came in and points at the nearest goal.
   - We have the recap and the offline card, so this is mostly copy and UI.
3. **A weekly update at a fixed day and time, with an update gift.** Grow a Garden's Saturday drop was its biggest lever.
   - Pick one slot, for example Saturday 17:00 UTC, which fits US afternoons and EU evenings.
   - Ship a free claimable gift for anyone who joins within 48 hours of it.
   - Put the slot on the store page, the Event card and the update announcement every week.
   - This pairs with the Notify Me work (#2766).
4. **Server-wide timed moments every 15 to 30 minutes**, in the Bee Swarm and Grow a Garden weather style. Make it a short shared happening with a countdown on the HUD, for example "Golden Hour: rare strays x2 for 3 minutes" at :00 and :30. It gives a reason to stay until the next one, and it shows other players acting together. Keep it free and never for sale.
5. **Co-play through invites, not private servers.** Private servers stay as they are, free with VIP and 50 Robux otherwise (Derek2, 2026-11-09), so CCU stays in public servers when it's low. Show an "Invite a friend: +Pals bonus" prompt after the first good moment (first Rare or the first Tier 2), never in the first 2 minutes.
6. **Keep servers small and full.** Already done: server size is 8 (Derek2, 2026-11-09). Revisit at about 100 CCU.
7. **Upload a gameplay video for Home.** Roblox measured up to +39% playtime from RFY with video. It needs a 15 to 30 second capture (the Laptop-Tester session can record it), and it needs Derek's OK because it is outward-facing.
8. **Pacing guard.** The first catch is guaranteed, but keep the later reward gradient: always show the next 2 or 3 tiers, with no big free rewards after the first 10 minutes beyond what's already there. A session-4 player should not be within one session of everything.
9. **Measure session 2 through 5, not just D1.**
   - Once PR #2776 is live, add first_session_end_reason (quit_state) and return-by-session-count to the dashboards.
   - Read Creator Analytics' qualified and deep play-through and bounce rate weekly.

Things not to do: chase CCU with AFK farms past 60 minutes (it adds no ranking), drop more early rewards to fix D1, or add more systems before the 5-minute number moves.

## Sources
- Roblox Discovery docs: https://create.roblox.com/docs/discovery
- Roblox Discovery FAQ: https://create.roblox.com/docs/discovery-faq
- Recommended For You signals (Mar 2025, updated Dec 2025): https://devforum.roblox.com/t/boost-your-discovery-with-the-improved-recommended-for-you-algorithm-and-analytics-for-creators/3587441
- How we are improving Home this year (Mar to Jul 2026): https://devforum.roblox.com/t/how-we-are-improving-home-this-year/4502571
- Grow a Garden's 8.9M CCU (GameDiscoverCo): https://newsletter.gamediscover.co/p/what-grow-a-gardens-89-million-ccu
- Grow a Garden CCU analysis: https://rolearn.dev/insights/grow-a-garden-ccu-record-analysis
- Retention mechanics of top games: https://rowatcher.com/news/how-top-roblox-games-keep-players-coming-back-retention-mechanics-that-work
- Sessions 2 to 5: https://rowatcher.com/news/why-your-roblox-game-bleeds-players-between-sessions-2-and-5
- Simulator retention clocks: https://rowatcher.com/news/simulators-and-obbies-need-different-retention-clocks
- Reward pacing: https://rowatcher.com/news/reward-pacing-in-roblox-why-generosity-kills-retention
- Server size at low CCU: https://rowatcher.com/news/why-your-roblox-game-dies-at-50-players-not-5-000
- Our data: stats-2026-11-09-1505.md; comps: docs/growth/comps.md
