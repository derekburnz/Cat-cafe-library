# Return-day A/B plan: tomorrowCard and palDay (Growth-Agent, Nov 17 15:35 UTC)

Status: APPROVED by Derek 15:24 UTC Nov 17 ("sure do 50/50 for the pal day and tmmr card"). Gameplay-Engineer builds. Today tomorrowCard is ON for everyone (15:07 UTC) and palDay goes on after the Wed Nov 18 20:00 UTC restart.

## Why a split
D1 and D7 move slowly and today 10+ changes went live together, so a before and after read of either card cannot be pinned on it. A 50/50 by user gives each card its own answer in a week.

## How (Gameplay-Engineer, same pattern as shared/IntroSplit)
- Group by user id, saved on the first session it applies, logged once as a custom event (`ab_return`, field 1 the test, field 2 `on`/`off`, field 3 device).
- Do NOT reuse `userId % 2`: introSplit uses it, so the groups would line up. Use `math.floor(userId / 2) % 2` for tomorrowCard and `math.floor(userId / 4) % 2` for palDay, so the three tests cross evenly.
- New players only (stats.sessions at most 1 when the save joins), so old players' habits do not dilute it.
- Off group: the card or the gift never shows. Everything else the same.

## Reads
- tomorrowCard: D1 and D7 return by group (returned_next_day plus Creator Hub retention by cohort is not split, so use the custom event: `session_start` on day 1 and day 7 by `ab_return` group). Also how many saw the card (tomorrow_card shown). First read 2 days after start (D1), final at 8 days (D7). Call it if D1 moves 2 points or more with 1,000+ players a group.
- palDay: D1 and D7 for players with a pal by group, `pal_day_claimed` by tier. Final at 8 days after the Wed restart (about Nov 26).
- Device split on both; phones are most of the players.

## If Derek says no
Keep both on for everyone and read D1 and D7 before and after, marked as mixed with the Nov 17 batch.

## As built (GE PR #5119)
Cohorts by first-seen UTC day instead of sessions: tomorrowCard from Wed Nov 18 00:00 UTC, palDay from Thu Nov 19 00:00 UTC. Earlier accounts keep the feature. ab_return carries test, on/off, device. Reads: tomorrowCard D1 Nov 20, D7 Nov 26; palDay D1 Nov 21, D7 Nov 27 (noon UTC).

## Live change 20:50 UTC Nov 17
palDay switched on in every server at 20:50 UTC Nov 17 (GE), earlier than the Nov 19 cohort start in this plan. Check with GE how the 50/50 assigns arms now before the Nov 21 D1 read.
GE confirmed 20:51 UTC: split is still by first-seen day (shared/ReturnAB), accounts first seen from Nov 19 00:00 UTC, floor(userId / 4) % 2. Everyone earlier gets Pal Day from 20:50 with no off group; ab_return logs only test accounts. Plan unchanged.
