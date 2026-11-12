# Catch a Cat Cafe: project memory (Derek's project, set up 2026-11-11)

Word-for-word copy of the project memory files (rule 29), as of 2026-11-12 12:24 UTC.

## MEMORY.md

- #1 RULE (Derek 2026-11-12 00:24 UTC): the coordinator makes NO new thread unless Derek says in his own words to make one. "A blanket go ahead does not count", and neither does a short reply like "test", "yes" or "ok" to an option the coordinator offered. If work needs a new thread, say so and wait. All 7 role threads exist.
- #2 RULE, NEVER STOP (Derek 2026-11-12 09:04 UTC, after all seven threads sat idle about 05:45 to 09:00 UTC with 14 issues and 5 PRs open): "#2 rule is there in instructions to continue you can get answers needed from me in morning and continue with next tasks" and "you had my global ok". (a) A thread that finishes a batch takes the next open issue at once, in any lane, and never ends its turn while open issues or PRs remain; a timed task or a wait on a build is not a reason to stop. (b) Items that need Derek's OK are parked with the coordinator as one line with a picture and work continues past them. (c) Under his global OK ("go with your recommendations", 03:06 UTC), pending OKs on pictures, prices and design choices are settled at the recommended pick: build and merge, he changes things later if he wants. Only what truly cannot be done without him waits (Studio or on device tests, posts under his Roblox account, ad budgets, restarts). (d) The coordinator checks thread states on every wake and at once sends a pick-up message to any thread that is idle, done, review_ready, blocked or failed while open issues remain. After a Fable usage reset ("fable reset continue") restart all seven.
- [derek-preferences](derek-preferences.md): Derek's standing preferences and how to talk to him
- Talking to Derek (2026-11-11): write as if he is impatient. Answer first, shortest plain wording, one short line per item. "Waiting on me" items: what he must do or decide, the options and the recommended pick, no background, no jargon, no PR numbers unless needed. Anything he must OK comes with a picture path from the Library in the project chat (threads make it); do not ask him to look in game when a picture can show it.
- Derek 2026-11-12 12:10 UTC: when he asks what waits on his OK, send a numbered list plus ONE png with all items together and the same numbers (Model-Agent builds it with Model-Agent/for-derek-2026-11-12/waiting-on-derek.py), so he answers by number.
- Derek 2026-11-11 21:47 UTC: library repo PRs (derekburnz/Cat-cafe-library) "always auto merge", do not ask. Asset moderation checks: Claude checks status itself. Branch cleanup: go (Sync-Agent). Arcade leaderboard reset after #3366 is live, plus a funnel for arcade and new features.
- Lane and state files: [cat-cafe-current-state](cat-cafe-current-state.md), [cat-cafe-setup-2026-11-11](cat-cafe-setup-2026-11-11.md), [design-agent-lane](design-agent-lane.md), [design-agent-asks-2026-11-12](design-agent-asks-2026-11-12.md), [growth-agent-lane](growth-agent-lane.md), [motion-fx-agent-lane](motion-fx-agent-lane.md).
- Derek 2026-11-11: "OWNER_KEY from public repo for anything". Threads may use the OWNER_KEY secret of the public game repo through Actions only, never printed or copied. Met the Owner badge is created by Claude in Chrome (Gameplay-Engineer).
- Project instructions applied 2026-11-11 from setup/project-instructions-filled.txt (NEVER STOP, TOP RULE, rules 1 to 25 and 27 to 30).
- Derek 2026-11-11 21:10 UTC: NO server restarts on publish until he says otherwise. Only exceptions: the restart at the update push 2026-11-12 22:00 UTC and the Friday 2026-11-13 22:00 UTC one (OK'd 12:20 UTC). Publishes do not force restarts (restart is hand-started; auto restart needs a save version change plus repo variable AUTO_RESTART 'true').
- Models: all threads and the project default are temporarily on Fable 5.2 medium. Switch back when he says so: Opus 5.5 high for Gameplay-Engineer and Model-Agent; Opus 5.5 medium for Design-Agent, Review-QA-Agent, Motion-FX-Agent; Sonnet 5.5 for Growth-Agent and Sync-Agent; project default claude-opus-5-5[1m].
- Mouse Dash (#3296, Derek 2026-11-11 23:51 UTC): replaces Circle Streak outright; Circle Streak is vaulted (code and assets kept); daily prizes, leaderboard and Arcade Legend title must keep working. Arcade flag OFF live since 2026-11-12 02:07 UTC (#3443); plan A is arcade back on with Mouse Dash at 22:00 UTC.
- Stats (Derek 2026-11-12 00:10 UTC): every stats update includes six benchmark tiles (average playtime, day 1 retention, day 7 retention, payer conversion, revenue per paying user, qualified play-through) with our value, percentile, change and genre 50th and 90th, plus the new funnels. Baseline: Growth-Agent/Research-Agent/dashboard/dashboard-2026-11-12-0015.png. Real values need his screenshot of Creator Hub > Analytics > Benchmarks.
- Derek 2026-11-12 00:44 UTC: the local code checker is dropped ("leave it out"). Threads rely on GitHub checks. Do not raise it again.
- UPDATE LAUNCH: Thursday 2026-11-12 5:00 PM Toronto (22:00 UTC). Contents: cat traits wizard, pool station, Mouse Dash and other big changes. At the push: restart servers (his go-ahead for that one restart; workflow started 21:50 UTC gives a 10 minute warning), a 1 hour event with boosts, global 2x money for the hour, 100 golden fish to everyone at 22:03 UTC on the clock (a slipped push needs the time changed first) with a banner. Tracking issue #3424 (Gameplay-Engineer leads). Derek OK'd the event picture, event text (card uses "Card version B"), banner, thumbnails and ads. Event card live: https://www.roblox.com/events/4928565040176562804, "Mystic Pool + Mouse Dash", "100 free golden fish!", 22:00 to 23:00 UTC; group announcement posted. Cat Traits and Mouse Dash thumbnails go up at launch. Growth-Agent records the player count 21:47 to 23:01 UTC and sends the table after 6 PM Toronto.
- LAUNCH DAY PLAN: go or no-go 19:55 to 20:00 UTC (Gameplay-Engineer); features not through review by 20:00 UTC stay off; merge freeze on main 21:00 to 22:10 UTC except #3434 (What's New rows, merges at the launch publish); launch run starts 21:48 UTC. Switches: cartTier6 (Day Cart top shelf) ON right after the restart; secretCats OFF until Friday's update; luckyCharm OFF (left alone); rareCatsTab ON at launch (#3539). Held until after 22:10 UTC and a Studio look: #3490 pool cutscene, #3513 opening cutscene off (#3162), #3515 stuck cat pointer, #3528 first rescue call-out. #3526 Saturday weekly gift stays unmerged until Saturday (it replaces the launch gift). #3407 CI change gets review after launch. #3092 is the friend's draft, left alone. Derek's Studio sitting: Review-QA-Agent/studio-list-2026-11-12.md, steps 1 to 5 before 3 PM Toronto (Town Square, bigger circles, Mouse Dash, Mystic Pool traits, money bag).
- Derek 2026-11-12 12:12 UTC, answers to the numbered list (Model-Agent/for-derek-2026-11-12/waiting-on-derek.png): 1 Secret cats on, yes (now Friday's update). 2 Secret cats in ads only as a dark shape. 5 "yes create" the away notification text in Creator Hub ("Your cats earned {amount} while you were away!", #3092; he must still reply "create the notification" in the Growth-Agent thread with his PC on). 6 yes to Saturday update contents and picture draft (#3523: Day Cart top shelf, Lucky Charm, Secret cats, pool cutscene, stuck cat pointer, cutscene off, weekly gift). 7 Golden Pond (#2745) option A: fish trading allowed, 250 fish a day cap, no fish trades for 24 hours after buying the pass. 8 yes to the first rescue pointer and call-out after launch. Later the same day: 3 Rare Cats tab ON with thresholds, 4 cutscene skip yes; see [[friday-update-2026-11-13]].
- Derek's PC (2026-11-12 01:44 UTC, "can control pc if needed"): Growth-Agent has a session on his desktop PC (DESKTOP-DFOGFG7), also how Ads Manager is read, view only. Used with OK'd content only: event card, thumbnails, group announcement, icon swaps. Never touches ad campaigns or budgets. The PC session will not publish, delete or change anything on his Roblox account on a relayed approval: Derek must reply in the Growth-Agent thread himself. Roblox refuses thumbnail adds from our key and the events script has never created a card. The PC must be on with Claude running and Chrome signed in to Roblox. Use only C:\Users\Derek\Downloads\catch a cat cafe\ (old Documents paths are gone); the hourly "CatCafe Usage Check" task is broken until he pastes the PowerShell line in the Growth-Agent thread.
- Icon: new game icon is option C (Model-Agent/store-and-ads/update-2026-11-12/out/CatCafe_Icon_I_MysticPoolUpdate.png), set by Derek. Countdown icons (#3453): the hourglass is the icon swapped by hand, each swap moderated; he said "swap icons when its time". Growth-Agent swaps on his PC Thursday Toronto time: 5 HOURS noon, 3 HOURS 2 PM, 1 HOUR 4 PM, NOW! 5 PM. Model-Agent suggests the rainbow icon again after the update week (his call).
- Ads (Derek 2026-11-12 01:31 UTC): CCC Nov 8/9 campaigns dropped; two "CCC 18+ Nov 10" campaigns run a few more days; he starts 2 new campaigns for females 18+ (plays and engagement). 25 new ad drafts delivered: Model-Agent/store-and-ads/ads-women-2026-11-12/all-25-ads.png and catch-a-cat-cafe-25-ads.zip (#3441, #3422). Ad reads Nov 14, 17 and 20. "What the game is" ads cost $0.10 to $0.13 a play, rarity and big number ads $0.27 to $0.57.
- Built and merged around the launch: camera move on landing removed (#3444); bigger station circles radius 8 (#3448); park bench (#3447); Interested prompt once per session (#3450); Town Square full rework (#3454); What's New board (#3457); Rummage Bin at camp 26, -10, 5 hits, 25% faster (#3458); rewards (#3460); loot card (#3464); Day Cart five new items, Tier 6+ (#3462); Oasis Spa sort (#3463); Secret cats Nebula, Glitch, Cafe Ghost (#3470, switch off); top 10 join chat line (#3488); Lucky Charm (switch off); Rare Cats chat tab (#3509, switch off); tablet and small phone fixes (#3517, #3519, #3524); rainbow on dark cats (#3521); loose palm leaves (#3520, #3525).
- Funnel read 2026-11-12: 140 of 582 players get a bait cat but never start the first rescue (covered by #3515 and #3528); 147 stall at the five different cats step and 33.7% reach Tier 2 (#3529 NEW tag and pointer); telemetry gaps #3530.
- Derek 2026-11-12 03:07 UTC: a Theme Park is the next area after Desert and Ruins (#2834). Idea only, no issue or build. Noted at Design-Agent/notes/next-area-ideas.md.- [friday-update-2026-11-13](friday-update-2026-11-13.md): next update is Friday 2026-11-13 22:00 UTC, not Saturday; Speed Shoes sale (Lucky Charm left alone), Secret cats, 3 golden crates gift; restart OK'd
- [friday-update-2026-11-13](friday-update-2026-11-13.md): NEXT UPDATE is Friday 2026-11-13 22:00 UTC, not Saturday. Restart OK'd. Speed Shoes featured sale (#3535, #3538), Lucky Charm left alone and off, Secret cats on Friday, 3 golden crates gift, same party. Tracker #3523.


## cat-cafe-current-state.md

---
name: cat-cafe-current-state
description: Live game state, flags, ids and open Derek decisions as of 2026-11-11 19:30 UTC (from Cat-cafe-library HANDOFF.md CURRENT STATE block)
metadata:
  type: project
  modified: 2026-11-11T20:50:10.211Z
---

State 2026-11-11 19:30 UTC (HANDOFF.md CURRENT STATE wins over the library's older project-memory.md):
- Restart 2 done 19:13 UTC (13 players before, 8 just after, 9 at 3 min; 10-min "Welcome Back Party" event after). swiftPaws5 is ON. AUTO_PUBLISH=true (every merge publishes), AUTO_RESTART unset.
- Restarts only in approved publish.yml runs (restart_servers=true, warn_players=true) by Gameplay-Engineer. Record CCU before the countdown and 30-60 s after (https://games.roblox.com/v1/games?universeIds=10773193456, field playing), announce and run a 10-minute /event after.
- Ids: place 119569792798199, universe 10773193456, group Creampuff Games 107520049, creator 40908216.
- New issues #3359 arcade follow-ups, #3360 rich customer money bags (needs design pass), #3361 Lost and Found partial claim, #3362 crate open "That didn't go through".
- Open PRs at 20:50 UTC: #3357 restart warning event line (draft, needs review), #3337 use all potions, #3336 rank chat titles, #3311 big tablet gate, #3310 funnel 3/4 min, #3092 away sender (draft, Derek decision).
- Branch cleanup (4 library branches, ~1180 merged game branches) must run from a Remote Control session on Derek's PC: library/Sync-Agent/notes/branch-cleanup-2026-11-11.md.

NO RESTARTS for now (Derek 2026-11-11 21:10 UTC, lots of players on): merges may auto-publish to new servers, but no restart, countdown or migrate step until Derek lifts it. A change that needs a restart merges only if it is safe unrestarted, else hold it and tell the coordinator.

Derek decisions (2026-11-11 20:58 UTC, Derek: "go with whatever you recommend"): Quick Bait and Big Quick Bait keep one shared timer; rule 30 restart check is in the instructions; no owner /ban command (use Creator Hub > Moderation > Bans); fish trades blocked 24h after the Golden Pond pass; Model-Agent builds Sage Sorrel and the Mystic Pool models; #3092 away sender stays a parked draft; Epic/rescue bar speed unchanged; Mouse Dash stays paused. Still on Derek: Ruins sign clipping spot (#3349), Met the Owner badge id for Config.Badges.metOwner.

Derek 2026-11-11 21:11 UTC: no server restarts on publish for now (lots of players on); threads keep working issues and PRs that need no input from him; all threads temporarily on Fable 5.2 medium (he has 2 Fable usage resets to use), revert to the roster models when he says.

Related: [[derek-preferences]], [[cat-cafe-setup-2026-11-11]]


## cat-cafe-setup-2026-11-11.md

---
name: cat-cafe-setup-2026-11-11
description: How this fresh project was set up from Cat-cafe-library START-HERE.md on 2026-11-11, the 7-thread roster with models, and what was still pending
metadata:
  type: project
  modified: 2026-11-11T20:50:16.155Z
---

Setup source: derekburnz/Cat-cafe-library START-HERE.md (then HANDOFF.md, README.md, library/Setup/*). Project instructions text to paste is library/Setup/0-project-instructions.txt (rules 1-24 plus 30, blanks to fill).

Roster (library/Setup/2-threads-and-models.md, routing table there): Gameplay-Engineer Opus 5.5 high (code, UI, CI, publish, restarts, uploads); Design-Agent Opus 5.5 medium; Review-QA-Agent Opus 5.5 medium; Motion-FX-Agent Opus 5.5 medium (when polish work exists); Model-Agent Opus 5.5 high (on demand); Growth-Agent Sonnet 5.5 (daily report 10:45 UTC, ads, stats); Sync-Agent Sonnet 5.5 (on demand). Derek pre-authorized the day-one three (Gameplay-Engineer, Design-Agent, Review-QA-Agent) in START-HERE; others start only when their work exists.

Done 2026-11-11: shared folder /mnt/project-files/<Thread>/ filled from library/<Thread>/ (Setup and Coordinator stay repo-only); this memory seeded.
Confirmed 2026-11-11 20:58 UTC (Derek took the recommendations): this is Derek's project, new branches start with claude/, his lane is the whole game, Derek handles uploads and store settings (threads ask first). Plan size not given. Day-one threads started by the coordinator. Instructions file to paste: /mnt/project-files/setup/project-instructions-filled.txt (NEVER STOP, TOP RULE, rules 1-25, 27-30; rule 26 retired since the game is public). Derek wants setup finished before issue work.
21:00 UTC: coordinator applied the filled instructions to the project itself and started all 7 role threads. Library copy of memory and instructions: Cat-cafe-library PR #7 (rule 29). Sync-Agent owns the full library sync (md skills, files, folders) and the pending branch cleanup via Remote Control on Derek's PC.

Rule 29: whenever project memory or instructions change, Sync-Agent copies them word for word to the library's memory/project-memory.md and memory/project-instructions.md.

Related: [[derek-preferences]], [[cat-cafe-current-state]]


## derek-preferences.md

---
name: derek-preferences
description: Derek's standing preferences for how the Catch a Cat Cafe project works and talks to him (loaded 2026-11-11 from the library's project-memory.md)
metadata:
  type: user
  modified: 2026-11-11T20:50:02.871Z
---

Derek (GitHub derekburnz) leads Catch a Cat Cafe, a Roblox game. Writing style: no emojis, no em or en dashes, no Oxford commas, concise prose that leads with the answer.

From the library's memory/project-memory.md (copied 2026-11-11):
- Never make Derek say "continue". Threads never sit blocked. Questions reach Derek only through the coordinator, one short line each (what's needed, options, recommendation), readable on mobile.
- Close issues and PRs as soon as the work merges, so open lists show only real work.
- Post every important result in project chat; Derek doesn't read threads.
- Coordinator never starts new threads unless Derek says so. Blanket OKs do not carry over to new work.
- Overnight OKs (e.g. "ok for everything tonight, use OWNER_KEY") last only that night.
- Stats asks: always give the 2-page stats recap compared against the Growth-Agent (old Research-Agent) baseline.
- GitHub throttle after the 11-11 suspension: batch API calls, no polling loops, space out pushes.
- Never upload videos or store media without Derek; send him the finished file, he uploads. Video uploads: keep the tab open until the bar finishes (a refresh burns 1 of 3 monthly uploads).
- Ad screenshots on PC stay unpushed. Derek holds ad changes until day 2-3.
- Derek drives PC and remote testing himself since 2026-11-11 13:50 UTC. Derek OK'd Claude in Chrome for reading Creator Hub info.
- Cats in pictures and ads are almost always a Legendary or Mythic.

Related: [[cat-cafe-current-state]], [[cat-cafe-setup-2026-11-11]]


## design-agent-asks-2026-11-12.md

---
name: design-agent-asks-2026-11-12
description: Derek's design asks of 2026-11-12 for the Thursday 22:00 UTC launch, each with its issue, decision and state
metadata:
  type: project
---

LAUNCH (Derek 2026-11-12 00:50 UTC): update releases Thu 2026-11-12 22:00 UTC (5 PM Toronto) with one restart, a 1 hour party and 100 golden fish at 22:03. Spec is issue #3420, file docs/design/cat-cafe/update-launch-2026-11-12.md (copy /mnt/project-files/Design-Agent/notes/update-launch-2026-11-12-3420.md). Party = Cafe Event record update-1112 (money 2, luck 0.5, three days, 4 showers, big false); gift = Config.UpdateGift id 2026-11-12 from 1794520980. Sent to Gameplay-Engineer (leads), Motion-FX-Agent (banner #3419) and the coordinator. Build tracking issue is #3424. Derek 01:06 UTC also asked for a quick first-visit cutscene at the Mystic Pool: issue #3430 holds the spec (once per account, 6 to 8 s, skippable, seen mark in tipsSeen, no restart), sent to Motion-FX-Agent and Gameplay-Engineer, not a launch blocker.

Derek 2026-11-12 02:06 UTC: bigger station circles, issue #3448 (rings radius 6 to 8, ranges +4, auto claim free things only), with Gameplay-Engineer after launch; picture /mnt/project-files/Design-Agent/for-derek-2026-11-12/station-circles-before-after.png.

Town Square rework #3454 (Derek 02:19 UTC): he OK'd the FULL rework at 02:44 with tweaks ("push feedback stand, day cart, spin wheel a little bit back and rallyboard a little forward the rest are good", then "use full also"). Final spots are in my 02:47 comment on #3454 (Spin -26,54; Day Cart 24,56; Feedback 28,-54; Rally board -44,53; rest as the issue table). Back was read as away from the cannon; the Feedback stand is the one that could go the other way. Model-Agent reruns the fit and redraws the picture; Gameplay-Engineer builds; must pass by 20:00 UTC or the five-move fallback ships. Bigger circles #3448 (radius 8) OK'd 02:09 UTC.

Rummage Bin #3458 (Derek 02:48 UTC): move it out of the Alleyway camp entrance (camp space 10.5,-8 to 26,-14), ReadyBang "!" when ready, 5 hits (new BinHits), BinBarSpeed 0.64 to 0.80, BinZoneWidth 0.42 to 0.22, first 3 rummages keep BinFirstEase. With Gameplay-Engineer; Model-Agent checks the spot and draws the picture. Thursday only if it passes by 20:00 UTC.

Rummage Bin prizes #3460 (Derek 02:50 UTC, "a bit better so people get a good starting boost"): first three wins fixed (2 Tuna + 10 fish; Alley Crate + Lucky Potion; Salmon + 10 fish), table Tuna 34% x2, fish 25% x8, Salmon 15%, potion 12%, crate 12%, golden crate 2%. Build with #3458. Derek OK'd the numbers 02:51 UTC ("that works"); he also saw the Town Square v2 pictures and the #3458 numbers and asked for no change.

Related: [[design-agent-lane]]

Day Cart (#3462): all Tier 6, flat coins: Honey Cream (Legendary bait, cart only) 1B, Comet Treat (Mythical bait, cart only) 3B, Big Lucky 5B, Big Gold Rush 8B, Mega Tip 20B. Derek said billions and tier 6+; bait swap and names are my assumption.

Oasis Spa sort (#3463, with Gameplay-Engineer, not a launch item): Sort toggle on the spa cat list, Rarity (default) or Level. Rummage Bin spot is now camp (26, -10) rotY 83.4 after Model-Agent's fit, Derek OK'd 02:59 UTC (noted on #3458).

Rummage loot card (#3464, with Gameplay-Engineer, built with #3458 and #3460): "You found:" card, one row per item (icon, name, amount), 4 s or tap, gold frame for golden crate; server sends the win as a list.

Friday update: see [[friday-update-2026-11-13]].


## design-agent-lane.md

---
name: design-agent-lane
description: Design-Agent thread's open work, thread ids and Mouse Dash swap state as of 2026-11-12 00:05 UTC
metadata:
  type: project
  modified: 2026-11-12T01:07:37.677Z
---

Thread ids (project chan_01MCxxGJfsqHYWej39x2j9jk, prefix cmsg_01MCxxGJfsqHYWej39x2j9jk): Design-Agent ...PLZP7qMpebFMmjtM1UJtJw, Gameplay-Engineer ...RceKfPpTMbdcBeJfbWjUPf, Review-QA-Agent ...5SFFx6iyzrxqoPEvMMm1p5, setup thread ...Ecp1oR3DmQDkuH7RPeBGow. Branch for this thread is claude/project-thread-gmf5up; restart it from origin/main after each merged PR.

How a spec PR goes: push, open PR, assign derekburnz, subscribe to PR events, ask Review-QA-Agent, arm auto-merge (MERGE) after its pass. Asking derekburnz for a review fails (he is the PR author), skip it. Every ask for Derek's OK needs a picture in /mnt/project-files/Design-Agent/for-derek-<date>/ with the path given to the coordinator.

OPEN PR (2026-11-12 12:15 UTC): #3533 docs (Golden Pond trade guard, Secret art rule, Derek's 12:12 answers), arm after Review-QA PASS, not inside the 21:00 to 22:10 UTC merge freeze. #3522 merged. After-launch checklist #3497; Saturday contents #3523 (Derek yes). Open calls and Derek's answers are in [[design-agent-overnight-2026-11-12]]. Never stop on a timed step.

Derek's asks of 2026-11-12 (launch spec #3420, cutscene #3430, circles #3448, Town Square #3454, Rummage Bin #3458) are in [[design-agent-asks-2026-11-12]].

NO RESTART: Derek 2026-11-12 00:44 UTC "leave it out" dropped the local code checker plan, so no thread restart and no check.sh run; rely on the GitHub checks.

Mouse Dash (#3296): spec docs/design/cat-cafe/mouse-dash.md is merged and current (swap in for Circle Streak, `mouseDash` on and `circleStreak` off, Circle Streak vaulted). To do later: record as-built readings in 4a, tune speed (section 6) if numbers drop after the swap.

Done and merged 2026-11-11: #3363 rich money bags spec (build #3382, Tier 5 cost 390M), #3391, #3398 Mystic Pool look, #3402 and #3406 Mouse Dash specs, #3336.

Facts worth keeping: the Mystic Pool needs NO restart (trait save is version 48, live since 2026-11-11 19:13 UTC); only the `traits` LiveFlag gates it. Arcade save is its own DataStore.

Waiting: #2834 on a live walk and QA. Review the halved pity timers on 2026-11-16. Update the library's `Design Agent.md` before a context reset.

Related: [[cat-cafe-current-state]], [[cat-cafe-setup-2026-11-11]]


## design-agent-overnight-2026-11-12.md

---
name: design-agent-overnight-2026-11-12
description: Design-Agent issues filed while Derek slept from 2026-11-12 03:06 UTC, with the assumptions he must confirm
metadata:
  type: project
---

Derek 2026-11-12 03:06 UTC: asleep, "don't wait for my decisions", go on recommendations, no on-device testing. Still no restarts except the 22:00 UTC launch one, nothing public under his account.

Filed (all with Gameplay-Engineer unless noted):
- #3470 Secret cats (Derek's ask): Secret chance = Mythical / 100 everywhere, income 300 as a keep-up rarity (pays at owner's best area), 3 cats (Nebula, Glitch, Cafe Ghost), hidden from Index until owned, LiveFlag `secretCats` off until a restart. Model-Agent makes the picture, Motion-FX-Agent the aura and beam.
- #3466 chat line when a top 10 leaderboard player joins (player idea).
- #3468 tackle complaint, design look, needs-derek: options A first dibs 4 s (my pick), B longer new player shield, C sorry gift, D leave.
- #3472 credit rule (Derek: credit feedback givers on the Thank You board and What's New). Public repo never holds player names; issues carry the feedback report key; only players who ticked "Feature my name" are named.
- #3463 Oasis Spa sort, #3464 rummage loot card.

Derek's answers 2026-11-12 12:12 to 12:14 UTC: Secret cats go on after launch (yes); Cafe Ghost look fine, Glitch and Nebula need redesign ("unique and cool", Model-Agent), so `secretCats` waits for those or goes on with Ghost alone; Secret cats only as a dark shape in ads; Saturday contents #3523 yes; #2745 fish trading: pond fish tradable, 250 a day cap, 24 h no fish offers after buying Golden Pond; stuck cat pointer and call-out yes. Still open with him: Rare Cats chat tab (#3053, recommended off for launch), opening cutscene off (#3162, recommended yes), Day Cart bait names, credit tick limit.

Filed from the Nov 11 read: #3529 NEW tag and pointer for five different cats (switch `newKindTag`), #3530 telemetry (built as PR #3532). After-launch list #3497.

Related: [[design-agent-asks-2026-11-12]], [[design-agent-lane]]


## friday-update-2026-11-13.md

---
name: friday-update-2026-11-13
description: Friday 2026-11-13 22:00 UTC update: Speed Shoes featured sale, Secret cats, party, 3 golden crate gift, restart OK'd (spec and tracker #3523)
metadata:
  type: project
---

**Friday update, 2026-11-13 22:00 UTC (5 PM Toronto).** Asked by Derek 2026-11-12 12:17 to 12:23 UTC. It replaces the Saturday 2026-11-14 update this week. Spec in the body of #3523, tick list of owners in its tracker comment (Design-Agent keeps it ticked). Design doc: docs/design/cat-cafe/update-2026-11-13.md.

- **Restart:** OK'd by Derek 12:20 UTC ("go with recommended"), 22:00 UTC Friday with the 10 minute warning. This is the second allowed restart after Thursday's; no others.
- **Featured item: Speed Shoes** (new, `speed_shoes`, Juniper's Mystery Market). +3 speed while carrying a cat (16 to 19, free runner is 20), adds with Swift Potion and Swift Paws, 500 golden fish, 375 on sale from 1794607200 to 1795212000. Derek OK'd the picks 12:23 UTC. Code #3535 (Gameplay-Engineer). Model #3538 (Model-Agent): a detailed draft is shown to Derek first, then model and test. Public text says "carry cats faster", no number.
- **Backpack** back to 400 at the update, stays in the shop. Long Net is featured the week after.
- **Lucky Charm (#3298):** left alone, no sale, `luckyCharm` stays off until Derek says.
- **Secret cats (#3470):** `secretCats` goes on Friday, not Thursday, with the redesigned Nebula and Glitch (Derek OK'd the new looks 12:23 UTC). Blacked out in the banner and all art outside the game. A cat whose redesign is late is skipped.
- **Gift at 22:03 UTC:** three golden crates (Golden Classic, Golden Alley, `highest_golden`), id "2026-11-13". Replaces the Saturday gift; #3526 stays unmerged.
- **Party:** same as Thursday, 1 hour, global 2x money, event id update-1113.
- **Event card, picture, icon and @everyone group post:** Growth-Agent text (Growth-Agent/update-2026-11-13/event-text.md), Model-Agent art. Posted after Thursday's update is live, only after Derek's own OK in the Growth-Agent thread.
- **Rare Cats chat tab (#3053, #3539):** `rareCatsTab` goes ON at Thursday's launch. Gold and rainbow finds from Legendary up, normal finds from Mythical up; the same thresholds for pop-ups and normal chat.
- **Opening cutscene skip (#3162, PR #3513):** yes, after Thursday's launch. Stuck cat pointer #3515 and call-out #3528 also after 22:10 UTC Thursday.
- **Golden Pond guard (#2745):** option A, to build.
- **Money numbers never go in the public repo.** They live in Growth-Agent/Research-Agent/key-stats-private/.


## gameplay-engineer-lane.md

---
name: gameplay-engineer-lane
description: Gameplay-Engineer open work, held PRs, Thursday launch run, Friday update and after-launch list as of 2026-11-12 12:30 UTC
metadata:
  type: project
  modified: 2026-11-12T12:23:06.570Z
---

State at 2026-11-12 12:30 UTC. Thursday launch is 22:00 UTC (5 PM Toronto), tracking issue #3424.

**Launch run (Gameplay-Engineer does it):**
- 19:55 to 20:00 UTC go or no-go: features not reviewed by then stay off. Merge freeze on main 21:00 to 22:10 UTC, except #3434 (What's New rows, PASS at f641ea41; take out rows of features staying off, Review-QA confirms the new head, arm about 21:00).
- 21:47 check no publish run is running or queued. 21:48 dispatch `publish.yml` (version_type Published, restart_servers true, warn_players true). Never start a second launch run; if the restart step fails use `restart-servers.yml`.
- After restart, `flags.yml` one at a time: arcade true, traits true, mouseDash true, circleStreak false, cartTier6 true, rareCatsTab true (Derek 12:19 UTC "3 on", needs PR #3539 merged first). secretCats and luckyCharm stay OFF tonight.
- Gift pays on the clock at 22:03 UTC (`Config.UpdateGift`, 100 fish). Tell Growth-Agent when servers are back. Post result to Derek, comment on #3424.
- Only one Roblox event card may exist; never dispatch `events.yml roblox-create`.

**PRs:**
- #3539 (#3537): announcements only for plain Mythical+ and gold or rainbow Legendary+ (Derek 12:19 UTC). In review; arm on PASS, must merge before 21:00.
- Held until after 22:10 UTC: #3532 onboarding numbers (#3530, PASS at 032514fe), #3515 stuck cat pointer (PASS; Motion-FX's #3528 stacks on it), #3513 intro no autoplay (needs Studio fresh account pass too), #3490 Mystic Pool cutscene (Derek's Studio look).
- #3526 Saturday gift: stays unmerged this week (Friday's crate gift replaces the plan).
- In progress: #3529 NEW tag, branch `claude/new-kind-tag` in /home/user/wt-new (stacked on the stuck pointer branch, switch `newKindTag` off). Done so far: shared/NewKind, Screens/NewKindTags, catch card line, switch registration. Left: goal card title, trail in UIController, telemetry report `new_kind_trail`, spec, UI gate scene. Answer for the issue: the Alleyway has 10 kinds and a wave of 11 holds 5 or more kinds 96.6% of the time.

**Friday update, 2026-11-13 22:00 UTC (#3523 spec, build issue #3535; restart OK'd by Derek's "go with recommended", recheck with coordinator before the run):** new featured item Speed Shoes (faster while carrying a cat, 500 fish base, on sale; Lucky Charm is left alone), Backpack back to 400 and stays in the shop, `Config.UpdateGift` learns crates (three golden crates, id "2026-11-13", from 1794607380), same party as Thursday (event id update-1113), secretCats on Friday (Nebula and Glitch are being redesigned; build a held skip so Cafe Ghost can go alone, #3470). Then #2745 trade guard: no golden fish offers for 24 hours after buying the Golden Pond pass (tradeFish stays off until QA).

**Roblox analytics limits (learned 2026-11-12):** 10 funnel names per experience; with old servers still sending old names the newest ones are dropped whole (first_hour_v3 and arcade_v1 were empty on Nov 11). Never add a funnel name while old servers still send the one it replaces. Custom events take three fields; the documented cap of 100 names is not enforced today (123 came back).

**How to work here:**
- Local checks from `games/cat-cafe/tools/cloudcheck`: `node analyze.mjs --tests`, `node run-tests.mjs --filter <Name>` (full run 12 minutes), `node uigate.mjs --scene A,B --out <dir>`. Never run stylua over `tests/`, only the spec file touched.
- Review-QA-Agent reviews every PR by message with the head sha; arm auto-merge (MERGE) only after its PASS on that exact head; disable auto-merge before pushing to an armed PR.
- Pictures for Derek go in the Library at `Gameplay-Engineer/for-derek-2026-11-12/`.
- Each worktree is about 1 GB and the disk filled once: remove merged worktrees.
- Publishes do not restart servers; only new servers run new code.


## growth-agent-lane.md

---
name: growth-agent-lane
description: Growth-Agent open work, standing duties, tools and reminders as of 2026-11-12 03:10 UTC
metadata:
  type: project
  modified: 2026-11-12T03:07:19.904Z
---

Growth-Agent thread (stats, funnels, ads reads, store copy). Role file: /mnt/project-files/Growth-Agent/Growth Agent.md. Related: [[cat-cafe-current-state]], [[derek-preferences]]

Hard limits: never touch spend, Ads Manager (view only), prices, budgets or store settings. Derek creates and toggles ads. Never dispatch publish, restart or upload workflows (analytics.yml and bug-reports.yml are fine).

How things are done:
- Ad numbers, Creator Hub errors/crashes and anything in his Roblox account: Remote Control on DESKTOP-DFOGFG7, folder C:\Users\Derek\Downloads\catch a cat cafe (the only folder to use, Derek 2026-11-12). Chrome there is signed in to Roblox. The PC session reads freely but publishes or changes things only on Derek's own words in the Growth-Agent thread.
- Roblox public API is blocked from the container shell; use WebFetch for player counts.
- Typed player feedback: bug-reports.yml (inputs day YYYYMMDD, count), read the job log. Last read 2026-11-12 03:00 UTC covered all of Nov 11.
- Daily stats read 10:45 UTC: one-shot reminder each day, re-armed after each read. Every stats update has six benchmark tiles (playtime, D1, D7, payer conversion, revenue per paying user, qualified play-through). Baseline: Research-Agent/dashboard/dashboard-2026-11-12-0015.png. Audience averages in the report are unweighted; read per-day rows before quoting a split.
- Ads judged on cost per play: keep under $0.15, cut over $0.25 at 15+ plays. CTR is flat across ads. "What the game is" ads win. Reads: Research-Agent/ads/, ads-log.md.
- Roblox facts: event title and subtitle limit about 25 characters, description 1,000; English icon and thumbnails only via Creator Hub; group announcement notify box exists only when posting; icon countdowns are hand swaps, each moderated.

Thursday update 2026-11-12 22:00 UTC (tracking #3424):
- Event card live: https://www.roblox.com/events/4928565040176562804. Group announcement posted with notify. Issue #3421 open only for after-launch lines (update line, store description).
- Icon swaps (#3453): Derek said "swap icons when its time" (message cmsg_01MCxxGJfsqHYWej39x2j9jkFYEgoVjQE5AhyuuKvHc25g, pass it to start_remote_control). Reminders 16:45, 18:45, 20:45, 21:50 UTC for 5 HOURS, 3 HOURS, 1 HOUR, NOW!. Files in docs/growth/store-art/2026-11-12-update/countdown/. Afterwards ask about returning to the normal icon.
- Player counts (#3423) at 21:47, 21:57, 22:02, 22:05, 22:30, 23:01 UTC into Growth-Agent/launch-2026-11-12/player-counts.md, table to Derek after 23:01.
- Telemetry: event_join, event_money, event_reward, update_gift (gift id 2026-11-12), event_shower (field 3 kind_outcome after #3437; reword the "by kind" row label). arcade_run field 1 is circles for Circle Streak and seconds for Mouse Dash.

Ads: Derek ended the CCC Nov 8/9 campaigns; two "18+ Nov 10" run on; two new female 18+ campaigns start Nov 12. 25 drafts in Model-Agent/store-and-ads/ads-women-2026-11-12/ (#3441, #3422). Reads Nov 14, 17, 20 (reminders set).

Other open: Nov 13 launch read and Arcade panel (#3378); What's new board (#2718) every 20 to 50 merges; cohort block later. Usage check task on the PC points at a missing Documents path; fix waits on Derek pasting a Set-ScheduledTask line (scripts are in ...\catch a cat cafe\cat cafe\cat-cafe-usage\).

Derek asleep from 03:06 UTC Nov 12: work on own recommendation, PC session read only, nothing new posted publicly.

Money numbers (payer conversion, Robux per paying user, purchase counts, ad cost per play) never go in the public game repo (coordinator 2026-11-12, project rule); keep them in the Library at Growth-Agent/Research-Agent/key-stats-private/. Player counts and funnel percentages are fine in docs/growth/key-stats.md.

Friday update Nov 13 22:00 UTC: Lucky Charm is out (Derek 12:21 UTC Nov 12); featured item is Speed Shoes (faster while carrying a cat, base 500, on sale; Design-Agent sets sale price and boost on #3523). Drafts: Growth-Agent/update-2026-11-13/event-text.md. Card and group post only on Derek's own reply in the Growth-Agent thread.


## model-agent-lane.md

---
name: model-agent-lane
description: Model-Agent open work, pictures waiting for Derek, ids, thread ids and gotchas as of 2026-11-12 11:10 UTC
metadata:
  type: project
---

Model-Agent thread (Derek's project). Role file and how-to: /mnt/project-files/Model-Agent/Model Agent.md. PRs: login derekburnz, branches claude/<topic>, Review-QA-Agent reviews the head, then Model-Agent arms auto-merge (MERGE). Pictures for Derek go in /mnt/project-files/Model-Agent/for-derek-2026-11-11/ with the path sent to the coordinator (this thread is at its attachment limit).

Derek 2026-11-12 09:04 UTC: "you had my global ok". Picture OKs settle at my recommended yes, do not hold builds or merges; he can still ask for changes. Not covered: public posts under his Roblox account, ad campaigns, restarts, store page uploads. He was unhappy threads went idle: when the lane is empty, look through open issues, ask Gameplay-Engineer and Design-Agent, then tell the coordinator.

Merge freeze on main 21:00 to 22:10 UTC 2026-11-12 (launch restart 22:00 UTC): no auto-merge landing then.

All my PRs are merged (2026-11-12): #3442 ads, #3459, #3477 camp props, #3481 baits, #3483 potions, #3498 Secret cat models (Nebula, Glitch, CafeGhost; ghost Transparency 0.5 via rbx_export.GHOST), #3502 Lucky Charm icon, #3512 and #3514 ShopIcons ids. Six icon ids: Model-Agent/store-and-ads/icon-ids-2026-11-12.md (approved, granted).

Waiting on Derek (via coordinator): secret-cats-built-3470.png (built models with Tabby, gold, rainbow) before `secretCats` goes on; drafts in Model-Agent/store-and-ads/secret-cats-lucky-charm-drafts/ (thumbnail, 3 ads, nothing uploaded). Rainbow Nebula is dull (rainbow rule dims dark coats to 70%, Motion-FX's Presets.rainbow.least).

Open (2026-11-12 12:05 UTC): #3525 Oasis Spa palm fronds, #3527 camp Growth stall valances, both in review; arm on PASS only if they land before 21:00 UTC (scheduled check 20:30 UTC). #3520 merged. Model checks: Model-Agent/tools/skill-gate/ (run.py, all.sh, triage.py, report-2026-11-12.md); full sweep of 523 models done, small flap and trim gaps in the big area sets left for after launch. Desert Growth pad colour: source and committed model disagree on main, keep the committed colour. Saturday picture draft: for-derek-2026-11-11/saturday-update-picture-draft.png.

Other: Town Square (#3454) and Rummage Bin (#3458) are with Gameplay-Engineer; tools in Model-Agent/town-square-3454/. Ad files: Model-Agent/store-and-ads/. Library repo copy done through 10:36 UTC (library PR #17; push to claude/project-thread-1rkbux, PR, merge).

Derek's decisions: Secret cats show in ads, thumbnails and store pictures only as a dark shape with a question mark, never the real look (2026-11-12 12:12 UTC); Saturday 2026-11-14 contents on #3523 and its picture draft are a yes; Mystic Pool keeps the built look; show models with a cat for scale; ads show the game and cats, few odds, only true claims.

Thread ids: Gameplay-Engineer cmsg_01MCxxGJfsqHYWej39x2j9jkRceKfPpTMbdcBeJfbWjUPf; Review-QA-Agent cmsg_01MCxxGJfsqHYWej39x2j9jk5SFFx6iyzrxqoPEvMMm1p5; Design-Agent cmsg_01MCxxGJfsqHYWej39x2j9jkPLZP7qMpebFMmjtM1UJtJw; Motion-FX-Agent cmsg_01MCxxGJfsqHYWej39x2j9jkNrad4YEGJyBhNwtniFXoh2; Growth-Agent cmsg_01MCxxGJfsqHYWej39x2j9jk3utQiHH2TzPj7jiwhsYeNb.

Gotchas: after build_all.py revert CatCafe_Palette*.png, ShinySparkle, sheet_*.png and put the CatCafe_Sign_VipPlate row back before the Trader row in manifest.json and gates.md; two art PRs both change the gates.md count line; keep `s.put` order in camps.py; worldscan needs PARTS_ONLY; top-down pictures rotate 180; cats `toes` is a 4-tuple; the Library re-encodes PNGs (compare pixels, not md5); cloud threads cannot reach roblox.com, Growth-Agent reads moderation state; cut-out renderer scratch copy has CUT_RAINBOW2 (the game's rainbow rule), copy kept in secret-cats-3470/.

Related: [[derek-preferences]], [[cat-cafe-current-state]]


## motion-fx-agent-lane.md

---
name: motion-fx-agent-lane
description: Motion-FX-Agent open work, PRs, asset ids, upload and moderation-check process as of 2026-11-12 09:40 UTC
metadata:
  type: project
  modified: 2026-11-11T23:59:18.852Z
---

Motion-FX-Agent (merged VFX, Animation, Sound lanes) state on 2026-11-12 09:40 UTC. The full restart handoff is the "Current state" part at the top of library/Motion-FX-Agent/Motion FX Agent.md (Cat-cafe-library, merged PR #10).

- Mouse Dash (#3296): #3404 and #3411 merged (`Effects/MouseDashFx.luau`, sheet `CatCafe_Sheet_Mouse` id 74952684733332). Derek OK'd the sounds. Owed: a look and listen in game.
- Launch banner (#3419): #3425 merged, `Effects/EventBanner.show({ kind, title, lines, seconds? })`, tap dismisses, 5 s stay (Derek 01:06 UTC). Gameplay wires it in #3431.
- Mystic Pool first walk-up cutscene (#3430): #3433 merged, `Effects/MysticIntroCut.play(station, onDone)`; Gameplay owns the trigger. Camera framing unseen, needs Studio.
- Cannon landing camera (#3444): #3449 merged. Cause read from code, not seen; needs a real cannon flight in Studio, revert if the camera still moves.
- Overnight 2026-11-12, all merged: loot card motion #3471 (`Effects/LootCardFx`); Oasis Spa sort toggle #3479; double sent buttons #3482 (client Net.luau SPACED and QUEUED, queue cap 8); Secret cat effects #3480 and #3492 (`Effects/SecretStray.luau`, beam from the server Folder "SecretBeacons"; inert until the `secretCats` flag). Pictures in /mnt/project-files/Motion-FX-Agent/for-derek-2026-11-12/ (spa-sort-toggle-3463.png, secret-cat-effects-sketch-3470.png, give-up-two-taps-3024.png).
- Morning 2026-11-12 (after Derek's "why did we stop": never idle, take any lane, ask Review-QA-Agent or Gameplay-Engineer for jobs): What's New rows #3496; spa fits small phones #3501; Give up needs two taps on touch #3504 (if tablet "cancelled" does not fall, move Give up to a corner on touch); Tier 6 potion glows #3506; Secret jingle and near twinkle #3507 (pitched Mythical sounds, no new files); console size UI gate sweep for #2871. Unseen in game: Secret effects and sounds, spa toggle, Give up.
- Derek 2026-11-12 00:44 UTC: "leave it out". The local code checker and the thread restarts are dropped; rely on the cloudcheck tools and the GitHub checks. A thread cannot restart itself anyway (switch_environment only changes the network).
- Moderation check: dispatch `run-luau.yml` on main with script=AssetCheck.luau and ids="<id> <id>"; it loads each asset on a real Roblox server (containers cannot reach Roblox hosts) and prints fetch, length and ours=.
- Uploads: `upload-image.yml` (path, branch, owner=group, type=Image) and `upload-audio.yml` (ref main, branch, only=<file stem>, owner=group, dry_run=false, record=uploaded.json). The run only prints the id; add it to Cues.luau, uploaded.json and the audio README by hand. Derek's 21:06 OK covers these.
- Actions runners can queue 10+ minutes; never `gh run watch` in the foreground for long. The full `node run-tests.mjs` takes about 14 minutes; use `--filter <Spec>` and let CI run the rest.
- `effects-list.md` conflicts often (everyone appends); keep both sides. CI's Selene and luau-lsp catch unused imports and literal union types passed through task.spawn that the cloud analyzer misses.
- The CI gate's luau-lsp is stricter than the cloud analyzer (type a table lookup of RBXScriptConnection as optional before a nil test). The library repo has no auto-merge; merge its PRs directly (Derek: library PRs always merge, do not ask).
- Leftovers: Garden Nursery tab icons (first tab sits under the Roblox menu on small phones; needs a layout fix), Mystic Pool rarity check in Studio, Arcade win plays the borrowed `indexReward` jingle.

Related: [[cat-cafe-current-state]], [[derek-preferences]]


## review-qa-agent-notes.md

---
name: review-qa-agent-notes
description: Review-QA-Agent working notes (verdict flow, what the thread cannot do, test tooling, where the full state lives), as of 2026-11-12 00:35 UTC
metadata:
  type: project
  modified: 2026-11-12T00:57:02.273Z
---

Full current state (passed PRs with heads, Mouse Dash open items, CI failure study) is in the library role file `library/Review-QA-Agent/Review QA Agent.md`, section "Current state, 2026-11-12 00:30 UTC" (library PR #13, merged to main 2026-11-12 00:31 UTC).

- Derek, 2026-11-12 00:44 UTC: "leave it out". The local code checker (luau-lsp, rojo, selene, StyLua in the cloud environment) is dropped: no restart for it, no `./check.sh` run, rely on the GitHub checks. The role file's "first thing after a restart" line is out of date on this point.
- The reviewer thread cannot arm or merge PRs (refused as "Merge Without Review"), in the game repo or the library repo. Owners arm their own PRs after a PASS on the exact head. Running downloaded tools or installers is also refused.
- Verdicts: owners ask with `message_thread` and get PASS, CHANGES NEEDED or SAME_CODE directly; the coordinator gets one line. Every verdict says whether a restart is needed (Derek 2026-11-11 21:10 UTC: no restarts for now).
- Review routine additions: run `node uigate.mjs --scene <Name>` for every UI file a PR touches, with main merged in. Count Telemetry.custom fields: only three are sent (FIELD_KEYS), a fourth is dropped silently (#3413 and mouse_dash_run from #3403 had four).
- cloudcheck: full `run-tests.mjs` takes about 15 minutes and 2 GB; never more than one at a time. Use `--filter <Spec>`. One `npm ci` in the main clone, symlink `node_modules` into each worktree. `get_job_logs` with `failed_only` and small `tail_lines` reads CI failures.
- Open at 00:35 UTC: #3413 (Mouse Dash telemetry) is CHANGES NEEDED, waiting on a new head from Gameplay-Engineer. Mouse Dash (#3296) still owes step 4b, AssetCheck for images 106053188764774 and 116753136904678, and a Studio run before `mouseDash` goes on and `circleStreak` goes off.
- Launch: update goes live Thursday 2026-11-12 22:00 UTC (5 PM Toronto) with one restart at the push, a 1 hour boost event, global 2x money and a 100 golden fish gift at +3 minutes (Derek, 00:50 UTC). Tracking issue #3424. Pre-push checklist: `/mnt/project-files/Review-QA-Agent/launch-checks-2026-11-12.md`. Launch PRs go first in the review queue.

**Why:** a fresh thread would otherwise retry arming, parallel test runs and tool installs.
**How to apply:** read with [[cat-cafe-current-state]] and the role file.


## secret-cats-dark-shape-rule.md

---
name: secret-cats-dark-shape-rule
description: Derek 2026-11-12, Secret cats may appear outside the game only as a dark shape (ads, thumbnails, store, posts)
metadata:
  type: project
  modified: 2026-11-12T12:17:30.494Z
---

Derek, 2026-11-12 12:12 UTC: Secret cats (Nebula, Glitch, Cafe Ghost) appear outside the game only as a dark shape. No ad, thumbnail, event card, group post or store picture may show their real look, including pictures already made. Store text may say a Secret tier exists once the switch is on, without naming or showing the cats.

**Why:** keeps the Secret tier a surprise for players.
**How to apply:** fail any ad, thumbnail or store art check that shows a Secret cat's real look. Written in docs/design/cat-cafe/secret-cats.md section 8. Related: [[growth-agent-lane]]

