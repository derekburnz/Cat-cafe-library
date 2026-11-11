# Funnels, drop-offs and audience split (issue #2391)

Research-Agent, 2026-11-08. Source: the daily `analytics` workflow run of 2026-11-07 (run 42391329127, Open Cloud, read-only), the code in `src/shared/Onboarding.luau`, `src/server/Services/Telemetry.luau` and `tools/opencloud/analytics.sh`, and Roblox's [Analytics Query API metrics page](https://create.roblox.com/docs/cloud/guides/analytics/metrics.md).

## 1. What the data says today: nothing readable yet
- **No new players in the last 7 days** (10-31 to 11-06). Only 1 returning player a day, almost surely Derek, with sessions rising from 2 to 61 minutes. Up to 3 players in the custom events.
- `onboarding_v4` (live since #1888) has **no players yet**, so Roblox does not even list it. The only onboarding funnel in the window is v2, with 2 players at 100% on every step: veterans, not new players.
- **No drop-off can be read before the soft launch.** The first real read is the gate read after the soft launch (release.md), and only once about 100 new players are in.
- **Platform, country and age: not in the report at all.** The script never asks for a breakdown by them. With 1 to 3 players they would show nothing yet anyway.

## 2. Problems found in the setup (fix before the soft launch)
1. **`catch_attempt` and `bait_cycle` show 0 runs** for the whole week, while the custom events show 120 `cat_caught`, 54 `net_swing` and 76 `bait_resolved`. On 11-03 the same funnel showed 49 runs. Either the funnel events stopped reaching Roblox after a catch change (the heart-bar rework, rescue changes) or Roblox does not report funnels this small. Needs a Studio check of the `funnelStep` calls (Gameplay-Engineer) before the soft launch, or catch data will be blind.
2. **No audience breakdowns.** Roblox supports these (exact dimension names):
   - `DailyActiveUsers`, `AverageSessionLengthMinutes`, `ForwardD1Retention`: by `Platform`, `OperatingSystem`, `Country`, `Locale`, `AgeGroupV2`, `Gender`, and `IsNewUser` (not on D1).
   - `FunnelUserTotalCount`: by `Platform`, `OperatingSystem`, `AgeGroup` (not V2), `Gender`, `IsNewUser`; **no Country**.
   Add an "Audience" section to `analytics.sh`: new players and D1 by Platform, Country and AgeGroupV2; average session by Platform; the onboarding funnel by Platform (phone versus PC drop-offs). Owner: Tools-Agent (tools folder).
3. **The onboarding funnel has no time markers** in the funnel itself, so "do they stay past 10 minutes, and to an hour" (Derek's goal) is only readable from custom events. Add a small separate funnel (below).

## 3. Funnel steps for the new features (Gameplay-Engineer, before the freeze Mon 11-09 18:00 UTC)
Recommend moving to **`onboarding_v5` now**: v4 has no players yet, so a reorder costs nothing, and the soft launch then starts on a clean funnel. Rules stay: names never change once shipped, IMPLIES and "reached or passed".
- **Audit every v4 step still fires** after the trimmed tutorial end and the one-press menus. A step that no longer fires shows as a fake 100% drop. Check `tut_3_shown`, `tut_4_shown`, `catch_card_opened` (now one press), `first_circle_hit` (the catch is now a heart bar, #2361), `first_window_opened`.
- **Add, in play order:**
  - after `first_catch`: `tackle_lesson_shown`, `tackle_lesson_done` (the forced cutscene, #2201/#2364; a client step plus done or skipped);
  - catch (heart bar): keep `first_circle_hit` as the shipped name, but log it on the first good press of the heart bar; add `first_catch_fail` as a custom event, not a step;
  - goal card / Grand Opening: `first_goal_done` (the first goal card goal finished) and `grand_opening_done` (all 8 milestones; Telemetry.grandOpening already counts them);
  - rescues: `first_rescue_started` and `first_rescue_done` stay; check they fire on one press (#2344).
- **New funnel `first_hour`** (one session per player, time steps only, so it cannot corrupt the order funnel): `joined`, `played_2m`, `played_5m`, `played_10m`, `played_20m`, `played_30m`, `played_45m`, `played_60m` (account playtime). This is the direct read of Derek's 10-minute-to-1-hour goal, and it can be split by Platform.
- `analytics.sh` reads the step names from `Onboarding.luau`, so it needs the v5 names and the new `first_hour` funnel (Tools-Agent, same PR or a follow-up).

## 4. What to read after the soft launch
- `onboarding_v5`: the biggest "lost since the step before" (onboarding-funnel.md has the step-by-step meanings).
- `first_hour`: share past 10 and 60 minutes, by Platform.
- D1 by Platform and Country; new players by AgeGroupV2.
- `catch_attempt`: caught / swing_hit by area (first area made easier in #2374).
Research-Agent writes that read into `docs/growth/key-stats.md` once there are about 100 new players.
