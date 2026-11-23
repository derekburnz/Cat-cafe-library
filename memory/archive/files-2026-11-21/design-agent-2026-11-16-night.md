---
name: design-agent-2026-11-16-night
description: Design-Agent overnight Nov 16: bowl first tutorial stack (#4523, #4711, #4697), Feedback in Menu #4704, Index titles #4710, Pace band #4511
metadata:
  type: project
  modified: 2026-11-16T01:15:56.375Z
---
Design-Agent work, night of 2026-11-16 UTC (Derek asleep, "get through all of them overnight").

- Bowl first tutorial (#4674): #4523 (Studio PASS by Sync, armed) -> #4711 (cannon pointer until first Launch, Hide tips pulse waits for Tier 2; based on #4523's branch, retarget to main before arming) and #4697 (bowl_step telemetry, also based on #4523's branch, retarget after).
- Index titles (#4709, PR #4710): Index prize `tag`s were toast text only, never ChatTags ids. Now ChatTags.INDEX_TITLES (page -> milestone -> title), read from profile.indexRewards; all/totalAll (100 cats) = title_cat_legend shared with the achievement. A new Catalog Index tag needs a ChatTags title (spec checks it, count 18).
- Feedback always in the Menu list (#4704, HUD._feedbackInMenu).
- Pace spec Tier 5 best-lawn band now 1.25 to 3 h (#4511 made Tier 4 2 Epics; median 1 h 41).
- Arming auto-merge from this thread is often refused by the auto mode check; Sync-Agent arms on request with Derek's message attached.
- menuFamily cleanup stack (#4657): Sync Studio PASS 02:18 UTC on #4658..#4691. Merge in order; retarget each next PR to main only after the one below merges (arming a stacked PR merges it into its base branch). #4695 last (LiveFlags count = main's off count minus 1).
- Arming is refused from Design-Agent: ask Sync-Agent to arm, attaching Derek's message.
- #4729 (claude/codes-menu-family) drops Codes.luau MenuFamily.on() checks; stacked on #4661, retarget to main after #4661 merges. After #4695 merges, MenuFamily.on still used by Panel, Quests, CafePass and MenuFamily itself, so only delete it once those are cleaned.
- For Derek's morning (coordinator call 03:46 UTC): #4478 found UIController never copied playSeconds/giftNext into UI state (gift ladder #2791 and #1936 store guard were dead live). Fixed; the #1936 money badge quiet (no price/pulse under 30 min play) now sits behind new storeGuard switch, OFF, for Derek to decide.
- Assumption logged: rainbow spawn pills keep QuietStart's 15 minute hold (#4005) on top of #4478's 5 minute newcomer quiet.
- Assumption logged: #4610 fish prices final at 50 fish a Robux on full price, no caps on Royal/King (protects Robux sales).
- 06:00 UTC: menuFamily cleanup done (#4658..#4695 merged, #4754 deletes MenuFamily.on, armed). #4750 Mystery Market no-sale card merged. Flag PRs go one at a time (Review-QA rule): main doesn't require up-to-date branches, so two armed OFF_BY_DEFAULT count PRs break main.
- #4224 gap 4 (Luck/buff chips, Roadmap only by free selection) left open: needs NextSelection links and a device check; padControls update is Wed Nov 25.
- 08:30 UTC: booth toys UI #4759 merged (HOLD/PUT AWAY cards, SPRAY/BONK ToyButton above the jump button, R and D-pad up; toys switch stays off until a restart and a phone/pad check). "More below" scroll cue #4766 passed review, waits to be armed.
- Harvest Hollow stack (#4382>#4397>#4401>#4420>#4428>#4433>#4439, #4435 on #4401): Design-Agent merged main down it on Nov 16. Save is v51 (Fusion took 50). The arch moved to (-30,0.1,40) after #4667. CatService harvest tables live in M (200-locals limit). #4382 is armed only just before the Nov 18 restart, because of the save bump.

## Nov 16 late morning (Design-Agent)
- Derek 11:02 UTC: Cherry Blossom Grove vaulted, no tier, he raises it when new tiers are needed (#4386 on-hold, #4423/#4446 unarmed). Better on Every Device update moved to Tue Nov 17. #4027 and #4068 closed.
- Drop-off read (Nov 15 data): coins wall mostly gone; 148 of 431 Tier 2 ready never pressed; bait cat to Tier 2 lost PC 28%, console 28%, phone 40%, tablet 40%. #3951 decision moved to Nov 17 read (day 1 not filled).
- Built: #4769 strip RANK UP button (armed), #4770 rank_up_ready_first zone field plus analytics rows (armed), #4774 for Derek's ask #4773 (ring and arrow on RANK UP everywhere, window button lit with no dim, pad selection). Full screen dim stays safe side only (Derek Nov 12 rule).
- TRAP: run StyLua only from games/cat-cafe (cd there first). From the repo root it ignores games/cat-cafe/.styluaignore and reformats src/server/Vendor/ProfileStore.luau (hit #4742 and #4779).
- #4779 (tutorial: no Park teleport after rank up, Cannon button dim and arrow after bowl cat; #4776/#4777) Studio PASS. #4782 closed for GE's #4781 (loading screen on for everyone, A/B ended).
