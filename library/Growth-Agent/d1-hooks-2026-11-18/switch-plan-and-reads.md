# D1 hooks: switch plan and reads (Growth-Agent, Nov 18 2026)
Spec: Design-Agent/d1-hooks-2026-11-18/d1-hooks-spec.md. Part D of #5285. Each switch on a UTC day apart, at least 2 h from any other switch.

| Order | Switch | Planned on (UTC) | First D1 read | Read lines |
|---|---|---|---|---|
| 1 | tomorrowBoard | Thu Nov 19 14:00 | Sat Nov 21 14:00 (Nov 19 cohort has a full day 2) | D1 (cohort Nov 19 vs Nov 17 and 18), Remind me opt-in rate, share of first-day players who tapped the board, day 3 to 7 returns from Nov 22 on |
| 2 | sleepoverBowl | Fri Nov 20 14:00 | Sun Nov 22 14:00 | D1 for fillers vs card seen and closed, fill rate |
| 3 | awayJar | Sat Nov 21 14:00 | Mon Nov 23 14:00 | D1, share of first-session players who saw the chip, Collect taps |

Why this order: tomorrowBoard answers Derek's 17:00 ask and has the widest reach (every new player from minute 4). sleepoverBowl needs a save field version bump, so a day later gives review time. awayJar is client only and the safest last.

Watch: if day 3 to 7 returns drop after the 500 golden fish day 2 prize, raise day 7, do not cut day 2.
Caution: Nov 17 to 18 analytics may be delayed (Creator Hub banner), so baselines use Nov 15 to 16 too. Any switch that is not merged by its slot moves to the next free day, keeping the 1 day gap.

## Part E switches (Design-Agent spec Design-Agent/first-90s-2026-11-18/first-90s-contextual-spec.md)
These change the first 3 minutes, so the main read is bounce under 60 s and 61 to 180 s, which shows the same day. They go at 02:00 UTC, 12 h from the D1 hook slots.
| Order | Switch | Planned on (UTC) | Read |
|---|---|---|---|
| 4 | needTips (five contextual pulses, none in first 90 s; Companion scene moves to first Park check-in or 3 min) | Fri Nov 20 02:00 | Bounce both windows Nov 20 vs Nov 18 to 19, first-session Rank Up rate, D1 from Nov 22 |
| 5 | autoEquipFirst | Sat Nov 21 02:00 | Bounce both windows, first catch time |
| 6 | firstCatchWow (Motion-FX) | Sun Nov 22 02:00 | Bounce 61 to 180 s, catches in first session |
When #5291 milestones_v1 reads, send Design-Agent the first step under 60%.

## tomorrowBoard check, Thu Nov 19 13:30 UTC
Not live. main (759c6166) has no tomorrowBoard key in shared/LiveFlags.luau and no PR in the repo names it; only the props PR #5298 (Daily Treat Board and Tomorrow Gift models, merged Nov 18 18:05 UTC) is in. No on minute yet, so no read is scheduled.
D1 baseline (Creator Hub, last 3 full cohort days it shows): Nov 13 2.74%, Nov 14 2.66%, Nov 15 2.76%, mean 2.72%. 7-day average to Nov 15 was 4.02%. Compare the first cohort after the on minute to 2.72%; read 2 days after the on minute.
Nov 19 13:57 UTC (GE): tomorrowBoard is PR #5451, armed, on minute to come. Its card reports tomorrow_board (tap, remind, ok, closed; once a session each) with device and "first"/"later" day.
Server age field #5444 live on new servers since 13:53 UTC (place version 1006): second field on first_move and tut_bowl_food, "0-60s"/"60-300s"/"300s+" plus " ready"/" waiting". Bowl hint reads from 13:53 on can split by it.
tomorrowBoard ON 14:37 UTC Nov 19 (new servers, place version 1010; full restart expected by about 15:10 UTC). D1 read Sat Nov 21 14:40 UTC: Nov 19 cohort vs baseline 2.72%, plus tomorrow_board tap/remind/ok/closed by device and first/later day. Also on today: rareCustomers 14:00, bowlWalkQuiet 14:19 (they share the Nov 19 cohort, so read D1 as the combined change).

- tiersEasy ON 21:48 UTC Nov 19 (flags run 44622261916): Tier 4 60k/7 kinds+Epic, Tier 5 400k/10+Legendary, Tier 6 3M/13+2 Legendaries, Tier 7 30M/17+Mythical. Read tier_4..tier_7 reach and playtime per player, Nov 18 vs Nov 20 UTC, scheduled Nov 21 15:00 UTC. Derek's focus now: bounce, playtime, D1.
