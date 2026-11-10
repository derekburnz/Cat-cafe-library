# Best day and hour: soft launch and going wide (issue #1956)

Research-Agent, 2026-11-07. Sources are blog analyses and estimates, not official Roblox numbers, so treat the hours as +/- 1-2 h.

## Recommendation
| Step | When (UTC) | US Eastern / Pacific | Why |
|---|---|---|---|
| Freeze | Mon 11-09 18:00 (as set) | 1 pm / 10 am | unchanged |
| Soft launch | **Wed 11-11 20:00** | 3 pm / noon | Start of the after-school ramp on a school day (US ramp starts about 3 pm ET), so real kids arrive. Gives about 42 h of play before a gate read on Fri 11-13 14:00, with a Thursday and Friday evening in between (Fri/Mon are busier than Tue/Wed). |
| Gate read | Fri 11-13 14:00 | 9 am / 6 am | At least 24 h of data (release.md section 2). |
| Go wide | **Sat 11-14 14:00** | 9 am / 6 am | Saturday is the busiest day (about 16 M concurrent at 19:00 UTC across tracked games) and the plateau runs 10+ hours. Launching about 5 h before the peak lets the first hour build into it. Matches the "early morning in the target time zone" advice and Saturday update day. Europe's afternoon overlaps. |
| Fallback if the gate fails | Sat 11-21 14:00 | | Same slot one week later. |

Avoid: **Tuesday** (quietest day: about 7.3 M at 8 am UTC) and any hour before about 15:00 UTC on weekdays when school holds players down. Thu 11-12 as the wide date works only as a weaker second choice (weekday peak is 3 to 5 hours, roughly 6 to 9 pm ET = 23:00 to 02:00 UTC).

## Ad timing
- Keep the soft launch organic (Derek, friends, a few testers); no paid ads, so the gate reads a clean funnel (the #1888 join-source split separates them).
- Start ads at go-wide: run Sat and Sun (weekend adds about 15 to 30% more players per hour), main window 14:00 to 03:00 UTC Saturday; weekdays after-school 20:00 to 02:00 UTC. Ramp days 1 to 2, cap daily spend, then move budget to the best click-through (guide: baseline $2,000 to $5,000 over 7 days, max $300 a day, directional).
- Post any announcement content inside one 2-hour window at launch.

## Evidence
- Busiest Saturday about 19:00 UTC (about 16 M), quietest Tuesday about 08:00 UTC (about 7.3 M); weekend average 12.2 to 12.5 M versus weekdays 8.7 to 9.8 M; Friday and Monday busier than Tuesday and Wednesday ([RoWatcher](https://rowatcher.com/news/when-is-roblox-busiest-we-mapped-every-hour-of-the-week), 89 days of tracked games).
- School-day trough about 8 am to 2:30 pm ET, after-school ramp from about 3 pm ET, weekday peak 6 to 9 pm ET; weekend plateau 10 am to 9 pm ET; North America peaks about 20:00 to 02:00 UTC, Brazil 18:00 to 00:00, Europe after school 14:00 to 18:00; overlap 19:00 to 23:00 UTC ([RoWatcher](https://rowatcher.com/news/the-roblox-weekend-effect-how-school-bells-shape-a-platform)).
- Launch early in the target audience's time zone; early November suits winter games; Thanksgiving break spikes traffic; December is crowded; avoid launching into competitors' big updates ([Rolearn](https://rolearn.dev/guidance/roblox-game-launch-timing-seasonal-strategy)).
- New-game discovery is said to run in two boosts (about 72 to 96 h of launch exposure, then an engagement re-check) judged on click-through, session starts and early D1 ([RoWatcher, unverified](https://rowatcher.com/news/roblox-s-algorithm-gives-new-games-two-boosts-then-nothing)). That is a reason not to waste the wide launch on a quiet slot.

## Caveats
Sources are third-party. Soft launch on a weekday means a smaller sample, so the gate should wait for about 100 new players. Check for a competitor's big event that weekend before committing. Derek confirms.
