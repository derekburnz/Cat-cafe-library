# Catch a Cat Cafe: project memory (Derek's project, set up 2026-11-11)

Word-for-word copy of the project memory files (rule 29), as of 2026-11-12 09:06 UTC.

## MEMORY.md

- #1 RULE (Derek 2026-11-12 00:24 UTC): the coordinator makes NO new thread unless Derek says in his own words to make one. "A blanket go ahead does not count", and neither does a short reply like "test", "yes" or "ok" to an option the coordinator offered (he deleted a test thread started that way). If work needs a new thread, say so and wait. Now the first rule in the project instructions.
- #2 RULE, NEVER STOP (Derek 2026-11-12 09:04 UTC, after all seven threads sat idle from about 05:45 to 09:00 UTC with 14 issues and 5 PRs open): "#2 rule is there in instructions to continue you can get answers needed from me in morning and continue with next tasks" and "you had my global ok". What must happen every time: (a) a thread that finishes a batch takes the next open issue at once, in any lane, and never ends its turn while open issues or PRs remain; a clock-timed task or a wait on a build is not a reason to stop, set a check and work something else meanwhile. (b) Items that need Derek's OK are parked with the coordinator as one line with a picture and work continues past them. (c) When Derek has given a global OK ("go with your recommendations"), pending OKs on pictures, prices and design choices are settled at the recommended pick: build and merge, do not hold, and he changes things later if he wants. Only what truly cannot be done without him still waits (Studio or on device tests, posts under his Roblox account, ad budgets, restarts). (d) The coordinator checks thread states on every wake and at once sends a pick-up message to any thread that is idle, done, review_ready or blocked while open issues remain. It never waits for Derek to notice, and never treats "waiting on Derek" as a reason for a thread to sit.
- [derek-preferences](derek-preferences.md): Derek's standing preferences for the project and how to talk to him
- Derek 2026-11-11: write everything in the project chat as if he is impatient: simple, brief and easy to read. Answer first, shortest plain wording, one short line per item, no long posts.
- Derek 2026-11-11: "waiting on me" messages must be brief, simple and easy to understand so he can tell exactly what is needed. One line per item: what he must do or decide, in plain words, with the options and the recommended pick. No background, no jargon, no PR numbers unless needed.
- Derek 2026-11-11 22:07 UTC: anything he is asked to OK or say "looks good" on must come with a picture shown to him in the project chat. Threads make the picture (render or screenshot), save it in the project Library and give the coordinator the path; the coordinator links it in the chat with the ask. Do not ask him to go look in game when a picture can show it.
- Derek 2026-11-11 21:47 UTC: library repo PRs (derekburnz/Cat-cafe-library) are "always auto merge", do not ask him. Arcade leaderboard: reset after #3366 is live, and set up a funnel for the arcade and the new features (Gameplay-Engineer with Growth-Agent). Branch cleanup: go (Sync-Agent). Asset moderation checks: Claude checks status itself instead of asking him.
- [cat-cafe-current-state](cat-cafe-current-state.md): game state, flags, ids, open PRs and open Derek decisions as of 2026-11-11
- [cat-cafe-setup-2026-11-11](cat-cafe-setup-2026-11-11.md): how this project was set up from START-HERE, roster with models, what is pending
- [design-agent-lane](design-agent-lane.md): Design-Agent open work, thread ids, #3360 money bag spec state
- [design-agent-asks-2026-11-12](design-agent-asks-2026-11-12.md): Derek's design asks of 2026-11-12 for the Thursday launch, each with its issue and state
- Derek 2026-11-11 (project chat): "OWNER_KEY from public repo for anything". Read as: threads may use the OWNER_KEY secret of the public game repo (through Actions, never printed or copied) for uploads and similar owner-only steps. Also: Ruins sign (#3349) clips at the top of the sign; Met the Owner badge is to be created by Claude using Claude in Chrome (routed to Gameplay-Engineer).
- Project instructions were applied by the coordinator on 2026-11-11 from setup/project-instructions-filled.txt (NEVER STOP, TOP RULE, rules 1 to 25 and 27 to 30). All 7 role threads exist; no new threads without Derek saying so.
- Derek 2026-11-11 21:10 UTC: NO server restarts on publish for now (lots of players on), until he says otherwise. Threads keep working through the issues and PRs they can do without his input. Only exception: the one restart at the update push on 2026-11-12 22:00 UTC (see the update line below).
- Derek 2026-11-11: all threads and the project default model are temporarily on Fable 5.2 medium (he has 2 Fable usage resets). Switch back when he says so: Opus 5.5 high for Gameplay-Engineer and Model-Agent; Opus 5.5 medium for Design-Agent, Review-QA-Agent, Motion-FX-Agent; Sonnet 5.5 for Growth-Agent and Sync-Agent; project default claude-opus-5-5[1m].
- Derek 2026-11-11 23:51 UTC, Mouse Dash (#3296): he OK'd the fixed art (v2, #3400) for upload, then said "Swap this in for the current arcade game and vault the other one" and "make sure the rewards/leaderboard stuff still works". Read as: Mouse Dash replaces Circle Streak outright (no side by side), Circle Streak is vaulted (out of play, code and assets kept), and daily prizes, leaderboard and Arcade Legend title must keep working through the swap. Gameplay-Engineer builds, Design-Agent updates the spec.
- Derek 2026-11-12 00:10 UTC (Growth-Agent thread): every stats update includes six benchmark tiles (average playtime, day 1 retention, day 7 retention, payer conversion, revenue per paying user, qualified play-through) with our value, percentile, change and genre 50th and 90th, plus the new funnels. Baseline page: Growth-Agent/Research-Agent/dashboard/dashboard-2026-11-12-0015.png. Real values need his screenshot of Creator Hub > Analytics > Benchmarks.
- Derek 2026-11-12 00:19 UTC: he changed the project default cloud environment (code checker setup script, for new sessions only). Running threads stay on the old one; testing it needs a session started after the change.
- Derek 2026-11-12 00:44 UTC: "leave it out". The local code checker is dropped: no thread restarts, no replacement threads, no check.sh run needed. Threads rely on the GitHub checks. Do not raise it again unless he does.
- Derek 2026-11-12 00:50 UTC, UPDATE LAUNCH: release "tomorrow at 5 pm" = Thursday 2026-11-12 5:00 PM Toronto (22:00 UTC). Contents: cat traits wizard, pool station, Mouse Dash and any other big change he is missing. Wanted: tracking issues; a drafted picture and description; a scheduled Roblox event that shows the hourglass countdown on the tile ("5h", "1h", "Now"); a group announcement with the same picture and text; at the push, restart servers (his go-ahead for that one restart), then a 1 hour event with our boosts, a global 2x money booster for the hour, and 100 gold fish to everyone 3 minutes after the restart with an announcement banner. Also draft new thumbnails and game images to add to the page list, and draft new ads left with Growth-Agent as an issue. Lanes: Gameplay-Engineer leads and holds the tracking issue; Design-Agent spec; Model-Agent pictures; Growth-Agent description, event and announcement setup, ads issue; Motion-FX-Agent banner; Review-QA-Agent launch checks. Derek sees the picture and text in the project chat before anything is scheduled or posted.
- Derek 2026-11-12 00:51 UTC: "ok to 1,2,3,4" = rare decor (#2734) ok, phone thumbnails (#2917) ok to upload, clip fixes (#3349) ok, money bag (#3381) ok at current size. Routed to Model-Agent. Studio test: he said "yes to all" in the Review-QA-Agent thread, read as one Studio sitting for pool, Mouse Dash and money bags once main is ready (Review-QA-Agent posts the steps).
- UPDATE LAUNCH state (2026-11-12): tracking issue #3424 (Gameplay-Engineer); #3416 picture, #3417 thumbnails, #3418 ad drafts, #3419 banner, #3420 spec, #3421 event text and scheduling, #3422 new ads, #3423 measure launch hour, #3430 Mystic Pool first visit cutscene (Derek asked for it; PR #3433, after launch). Derek OK'd: event picture (Model-Agent/for-derek-2026-11-11/update-event-picture-3416.png), event text (Growth-Agent/launch-2026-11-12/event-text.md; Roblox refused the long text, so the card uses "Card version B", cuts only, shown to Derek 01:34 UTC), banner ("click to dismiss or after 3-5 seconds"), thumbnails and ads (Model-Agent/store-and-ads/update-2026-11-12/out/). Derek also asked: record the player count a couple of minutes before the restart (Growth-Agent, readings 21:47 to 23:01 UTC, table to him after 6 PM Toronto), and make sure publishes are not force restarting servers (they are not: restart is hand-started only; auto restart needs a save version change plus repo variable AUTO_RESTART 'true', which no thread can read). Launch restart: workflow started 21:50 UTC gives a 10 minute warning, restart at 22:00 UTC. Features not through review by 20:00 UTC stay off. The launch gift runs on the clock (22:03 UTC), so a slipped push needs the time changed first.
- Derek 2026-11-12 01:44 UTC: "can control pc if needed". Growth-Agent has a session on his desktop PC (also how Ads Manager numbers are read, view only). Used for, with OK'd content only: creating the launch event card by hand if the script create keeps failing (exactly one card, coordinate with Gameplay-Engineer), adding phone thumbnails 2 to 5 now (Growth-Agent/Research-Agent/thumbnails/2026-11-10-phone-set/upload/, keep picture 1, leave the Home Page tab alone) and Cat Traits plus Mouse Dash thumbnails at launch, and posting the group announcement after the event exists. Not to touch ad campaigns or budgets. Coordinator posts screenshots of each result to Derek. Roblox refuses thumbnail adds from our key, and the events script has never created a card (Nov 9 card was by hand). The PC session will not publish, delete or change anything on his Roblox account on a relayed approval: Derek must reply in the Growth-Agent thread himself.
- Derek 2026-11-12 01:22 UTC: new game icon = option C (Model-Agent/store-and-ads/update-2026-11-12/out/CatCafe_Icon_I_MysticPoolUpdate.png, PR #3438). He sets it himself now ("I will add it now"); we do not touch the icon except for the countdown swaps below. Model-Agent suggests going back to the rainbow icon after the update week (his call).
- Derek 2026-11-12 01:31 UTC, ads: he dropped the CCC Nov 8/9 campaigns (CTR fell off); the two "CCC 18+ Nov 10" campaigns run a couple more days with many ads off; tomorrow he starts 2 new campaigns targeting females 18+, one for plays and one for engagement. He asked for 25 new ad drafts, easy to see on mobile, aimed at a female audience, Thursday update content allowed, delivered as ONE zip with all 25 plus ONE big PNG showing them all (Model-Agent draws, brief at Growth-Agent/ads-female-25/brief.md, tracked on #3422). Growth-Agent does the final read of the old campaigns from the PC session; ad reads Nov 14, 17 and 20. Delivered: Model-Agent/store-and-ads/ads-women-2026-11-12/all-25-ads.png and catch-a-cat-cafe-25-ads.zip (#3441, PR #3442 held until he OKs or changes numbers). Ad read: "what the game is" ads cost $0.10 to $0.13 a play, rarity and big number ads $0.27 to $0.57.
- LAUNCH DONE so far (2026-11-12 about 02:00 UTC): event card live, made by hand on his PC: https://www.roblox.com/events/4928565040176562804, title "Mystic Pool + Mouse Dash", subtitle "100 free golden fish!" (title and subtitle limit 25 characters), Nov 12 22:00 to 23:00 UTC. Group announcement reposted with notify members (his OK in the Growth-Agent thread). Derek added thumbnails 2 to 5 himself; Cat Traits and Mouse Dash thumbnails go up at launch.
- Derek's new issues 2026-11-12 about 02:00 UTC (all routed to existing threads): remove the arcade machine and its circle for now, priority, "will be replaced tomorrow" (#3443, PRs #3445, #3446; `arcade` flag OFF live since 02:07 UTC; plan A is arcade back on with Mouse Dash at 22:00 UTC); landing still moves the camera, remove (#3444, PR #3449); bigger station circles for step on auto claim (#3448, he OK'd radius 8 "ok for that size", picture Design-Agent/for-derek-2026-11-12/station-circles-before-after.png, built after launch work); park bench on the Park circle (#3447, PR #3452); prompt players to mark Interested on the event 3 to 10 minutes into the game (#3450, PR #3451, once per session); rework the Town Square layout for the update (#3454, nothing moves until he OKs the before and after picture from Model-Agent; full rework needs his OK by about 09:00 UTC, fallback moves only the Spin Wheel and Feedback stand).
- Countdown icon (#3453, PR #3455): the tile hourglass is the game icon swapped by hand, no built in Roblox feature, each swap is moderated. Derek OK'd the sheet (Model-Agent/for-derek-2026-11-11/update-countdown-icons-3453.png, "that works") and said in the Growth-Agent thread 02:30 UTC "swap icons when its time". Growth-Agent does four swaps on his desktop PC Thursday Toronto time: 5 HOURS at noon, 3 HOURS 2 PM, 1 HOUR 4 PM, NOW! 5 PM. PC must stay on and signed in to Roblox in Chrome.
- Studio sitting: Review-QA-Agent posts the steps when main has all launch PRs (at 02:30 UTC still out: #3436, #3413, #3439, #3445, #3446, #3449, #3451, #3452; slow check queue, nothing red).
- Derek 2026-11-12 02:32 UTC: "I moved everything that was in documents to the cat cafe folder in downloads so only use that one going forward". On his desktop PC (DESKTOP-DFOGFG7) use only C:\Users\Derek\Downloads\catch a cat cafe\. Old Documents paths (Documents\cat-cafe, Documents\cat-cafe-usage, Documents\cat-cafe-dev-*.rbxl) are gone; the exact new subfolder names are not checked yet, and the hourly "CatCafe Usage Check" task may still point at the old path.
- Derek 2026-11-12 03:06 UTC: "I am going to sleep continue working through all issues/pr's possible don't wait for my decisions or to say continue go with your recommendations and make assumptions where needed. I hope to wake up to almost all issues done. (no on device testing will be able to be done during this time)". Threads keep working, go with their recommendations and note assumptions. Limits that stay: no restarts before the launch restart, nothing public under his account without his own OK, 20:00 UTC cutoff for launch features, no new threads.
- New issues, night of 2026-11-12: What's New board #3457 (PR #3434 merges at the launch publish); Rummage Bin #3458 (spot OK'd at camp 26, -10, 5 hits, 25% faster, about half the area); rewards #3460 (OK'd); loot card #3464; Day Cart #3462 (five new items, billions, Tier 6+); Oasis Spa sort #3463; Town Square full rework OK'd with four tweaks (#3454, PR #3461, needs a Studio walk before 20:00 UTC); bigger circles PR #3456; the usage check task on his PC is broken by the folder move until he pastes the PowerShell line in the Growth-Agent thread.
- Overnight 2026-11-12 (merged by 05:25 UTC): Day Cart top shelf (#3484, #3485, #3491, switch off), Rummage Bin rework and loot card (#3465, #3474, #3493), Secret cats parts 1 to 3 (#3486, #3487, #3489, switch off; issue #3470, looks Nebula, Glitch, Cafe Ghost), top 10 join chat line (#3488), 25 ads (#3442), bait and potion art (#3481, #3483), camp props off circles (#3477). Mystic Pool cutscene PR #3490 held for a Studio look. Pictures in Model-Agent/for-derek-2026-11-11/ (secret-cats-draft-3470.png, day-cart-baits-3462.png, day-cart-potions-3462.png, ad-pair-no-text-vs-three-words-3422.png) are settled at "yes" under his global OK of 09:04 UTC unless he says otherwise.
- Derek 2026-11-12 03:07 UTC: "note down an area theme park for the next area when we need it". Idea only: a Theme Park is the next area after Desert and Ruins (#2834). No issue and no build now. Noted for Design-Agent at Design-Agent/notes/next-area-ideas.md.
- [growth-agent-lane](growth-agent-lane.md): Growth-Agent open work, standing duties and reminders as of 2026-11-11
- [motion-fx-agent-lane](motion-fx-agent-lane.md): Motion-FX-Agent open work, asset ids, upload OK and next work as of 2026-11-11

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

NO OPEN PR (2026-11-12 03:40 UTC): #3473 overnight specs merged (day-cart.md section 5, secret-cats.md, idea-credits.md section 8); #3427 launch spec merged. Overnight issues are in [[design-agent-overnight-2026-11-12]].

Derek's asks of 2026-11-12 (launch spec #3420, cutscene #3430, circles #3448, Town Square #3454, Rummage Bin #3458) are in [[design-agent-asks-2026-11-12]].

NO RESTART: Derek 2026-11-12 00:44 UTC "leave it out" dropped the local code checker plan, so no thread restart and no check.sh run; rely on the GitHub checks.

Mouse Dash (#3296): spec docs/design/cat-cafe/mouse-dash.md is merged and current (swap in for Circle Streak, `mouseDash` on and `circleStreak` off, Circle Streak vaulted). To do later: record as-built readings in 4a, tune speed (section 6) if numbers drop after the swap.

Done and merged 2026-11-11: #3363 rich money bags spec (build #3382, Tier 5 cost 390M), #3391, #3398 Mystic Pool look, #3402 and #3406 Mouse Dash specs, #3336.

Facts worth keeping: the Mystic Pool needs NO restart (trait save is version 48, live since 2026-11-11 19:13 UTC); only the `traits` LiveFlag gates it. Arcade save is its own DataStore.

Waiting, no work for Design-Agent yet: #3162 blocked until the Nov 12 tutorial read (about 10:45 UTC), #2834 waits on a live walk and QA, #3298 Lucky Charm waits on Derek. Review the halved pity timers on 2026-11-16. Update the library's `Design Agent.md` before a context reset.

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

Waiting on Derek in the morning: Secret cat assumptions, #3468 pick, credit opt-in limit, Day Cart bait names and odds.

Related: [[design-agent-asks-2026-11-12]], [[design-agent-lane]]


## gameplay-engineer-lane.md

---
name: gameplay-engineer-lane
description: Gameplay-Engineer open work and launch facts for the Thursday 2026-11-12 22:00 UTC update (tracking issue #3424)
metadata:
  type: project
  modified: 2026-11-12T04:45:00.000Z
---

Launch tracking issue: #3424 (run order in its comments). Spec #3420.

Facts learned the hard way:
- The game page's English thumbnail list cannot be changed by store-media.yml (Roblox code 26); only Creator Hub.
- Roblox event titles and subtitles over about 25 characters are refused (API says InvalidTitleOrDescription; 26 failed, 24 passed; long descriptions are fine). The launch card was made by hand in Creator Hub: event id 4928565040176562804. Never create a second card. Growth-Agent has a session on Derek's desktop PC (Derek: "can control pc if needed") for Creator Hub work: thumbnails, group posts, event cards.
- Automatic publishes restart servers only if the save version changed AND repo variable AUTO_RESTART is true. The launch restart is a manual dispatch at 21:50 UTC (10 minute warning, restart at 22:00), after Growth-Agent's 21:57 player count.
- StyLua: only `stylua src` from games/cat-cafe, never on uigate-scenes.luau or tests/.

Launch state 2026-11-12 02:12 UTC: `arcade` switch is OFF since 02:07 UTC on Derek's ask (#3443, "remove the arcade machine ... will be replaced tomorrow"); #3445 removes the cabinet and ring while off. Flags at 22:00 (all wait for the go): traits on, arcade ON, mouseDash on, circleStreak off. #3450/#3451: Interested ask for the event (Config.UpdateEventId; set it for each new event). Go or no-go 20:00 UTC; launch publish with restart dispatched 21:50 UTC. After launch: Saturday's update sets Config.UpdateGift back to the weekly gift (id 2026-11-14).

Derek asleep from 03:06 UTC: work the queue on recommendations, note assumptions on issues, no restarts before 22:00 UTC, nothing public without his OK. #3434 What's New rows (closes #3457) HOLD until the launch publish; drop rows for anything not on main. Pictures for Derek: /mnt/project-files/Gameplay-Engineer/for-derek-2026-11-12/. UI pictures: UI gate svgs rendered with Playwright.

State at 2026-11-12 04:45 UTC: merged #3456, #3439, #3461, #3476, #3484, #3485 (Day Cart, behind LiveFlag `cartTier6`, off). Armed: #3465 bin, #3474 loot card, #3486 Secret cats part 1, #3488 top 10 join chat line (#3466). Passed review, stacked, arm each once its base is main: #3487 (part 2, SECRET tag and Index page) then #3489 (part 3, review follow-ups). In review: #3490 Mystic Pool cutscene trigger (#3430). Secret cats (#3470) sit behind LiveFlag `secretCats` (off); before it goes on: a restart with the build on every server, Derek's OK on the assumptions, bait card check. Save rule: ProfileSchema drops lure, potion and cat ids an older server build does not know, so any new saved catalog id goes behind an off LiveFlag turned on only after a restart. cartTier6 goes on after the restart with Derek's go.

Checks before every push (no Studio or check.sh here): from games/cat-cafe/tools/cloudcheck `node analyze.mjs --tests`, `node run-tests.mjs --filter X` (full run 17 min, in background), `node uigate.mjs --scene A,B --profile phone --out dir`. The cloud analyzer misses some table cast errors CI's luau-lsp catches, so also run a real luau-lsp 1.70.1 with a rojo sourcemap (download both into the scratchpad). Config.spec pins every top level Config value: add new ones to its table. The UI gate cannot draw world billboards; make a labelled drawing instead. Review-QA-Agent reviews by message (PASS or SAME_CODE on an exact head); disable auto-merge before pushing to an armed PR. Still open: loot card should call LootCardFx.play after #3474 merges; "Mega Money" vs "Mega Tip" potion name to settle with Design-Agent; #3472 credits run at ship time (never a player name in the repo).

**Why:** a later thread would otherwise have to re-ask all of this. **How to apply:** read #3424 first, then check each PR's real state on GitHub before acting, since this list goes stale fast.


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


## model-agent-lane.md

---
name: model-agent-lane
description: Model-Agent open work, PRs, pictures waiting for Derek, thread ids and gotchas as of 2026-11-12 03:30 UTC
metadata:
  type: project
  modified: 2026-11-12T03:26:17.108Z
---

Model-Agent thread (Derek's project). Role file and how-to: /mnt/project-files/Model-Agent/Model Agent.md. PRs: login derekburnz, branches claude/<topic>, Review-QA-Agent reviews the head, then Model-Agent arms auto-merge (MERGE). Pictures for Derek go in /mnt/project-files/Model-Agent/for-derek-2026-11-11/ with the path sent to the coordinator (this thread is at its attachment limit).

Derek 2026-11-12 03:06 UTC went to sleep: work lane issues on own recommendation, note assumptions on the issue, queue pictures for his morning. No restarts, no uploads or public posts without his own OK.

Armed, waiting on checks (03:30 UTC): #3442 25 ads; #3459 Codes Cat circle radius 8; #3477 camp props off the 8 stud circles (#3469); #3481 Honey Cream and Comet Treat bait art; #3483 Big Lucky, Big Gold Rush, Mega Tip potion art (has #3481 merged in). All #3462 art names follow the existing rules; icon uploads wait for Derek's OK. Potion liquid colours for Theme: big_lucky_potion 3FB65C, big_gold_rush_potion FFD24D, mega_tip_potion F2932B.

Waiting for Derek's eyes (pictures in for-derek-2026-11-11/): secret-cats-draft-3470.png, day-cart-baits-3462.png, day-cart-potions-3462.png, ad-pair-no-text-vs-three-words-3422.png, camp-circles-clear-3469.png.

Secret cats (#3470): draft models, roster.diff and README in /mnt/project-files/Model-Agent/secret-cats-3470/. Add to cats.ROSTER only after Derek OKs the looks and the Secret rarity exists, never under Mythical. Cafe Ghost Transparency about 0.5; body part stays PrimaryPart for all three.

Other: Town Square (#3454) and Rummage Bin (#3458, camp spot 26, -10 rotY 83.4) are with Gameplay-Engineer for Layout.luau; tools in Model-Agent/town-square-3454/. Ad files: Model-Agent/store-and-ads/ (ads-women-2026-11-12, ads-pair-3422, update-2026-11-12). Library repo copy of the new folders is not done.

Derek's decisions: Mystic Pool keeps the built look; show models with a cat for scale; ads show the game and cats, few odds, only true claims.

Thread ids: Gameplay-Engineer cmsg_01MCxxGJfsqHYWej39x2j9jkRceKfPpTMbdcBeJfbWjUPf; Review-QA-Agent cmsg_01MCxxGJfsqHYWej39x2j9jk5SFFx6iyzrxqoPEvMMm1p5; Design-Agent cmsg_01MCxxGJfsqHYWej39x2j9jkPLZP7qMpebFMmjtM1UJtJw; Motion-FX-Agent cmsg_01MCxxGJfsqHYWej39x2j9jkNrad4YEGJyBhNwtniFXoh2; Growth-Agent cmsg_01MCxxGJfsqHYWej39x2j9jk3utQiHH2TzPj7jiwhsYeNb.

Gotchas: after build_all.py revert CatCafe_Palette*.png, ShinySparkle, sheet_*.png and put the CatCafe_Sign_VipPlate row back before the Trader row in manifest.json and gates.md; two art PRs both change the gates.md count line, so merge one branch into the other; keep `s.put` order in camps.py; worldscan needs PARTS_ONLY (Model-Agent/tools/worldshot/); top-down pictures rotate 180; cats `toes` is a 4-tuple.

Related: [[derek-preferences]], [[cat-cafe-current-state]]


## motion-fx-agent-lane.md

---
name: motion-fx-agent-lane
description: Motion-FX-Agent open work, PRs, asset ids, upload and moderation-check process as of 2026-11-12 05:05 UTC
metadata:
  type: project
  modified: 2026-11-11T23:59:18.852Z
---

Motion-FX-Agent (merged VFX, Animation, Sound lanes) state on 2026-11-12 05:05 UTC. The full restart handoff is the "Current state" part at the top of library/Motion-FX-Agent/Motion FX Agent.md (Cat-cafe-library, merged PR #10).

- Mouse Dash (#3296): #3404 and #3411 merged (`Effects/MouseDashFx.luau`, sheet `CatCafe_Sheet_Mouse` id 74952684733332). Derek OK'd the sounds. Owed: a look and listen in game.
- Launch banner (#3419): #3425 merged, `Effects/EventBanner.show({ kind, title, lines, seconds? })`, tap dismisses, 5 s stay (Derek 01:06 UTC). Gameplay wires it in #3431.
- Mystic Pool first walk-up cutscene (#3430): #3433 merged, `Effects/MysticIntroCut.play(station, onDone)`; Gameplay owns the trigger. Camera framing unseen, needs Studio.
- Cannon landing camera (#3444): #3449 merged. Cause read from code, not seen; needs a real cannon flight in Studio, revert if the camera still moves.
- Overnight 2026-11-12 (Derek asleep from 03:06 UTC, go on recommendations), all merged: loot card motion #3471 (`Effects/LootCardFx.play(card, rows, icons)`; Gameplay swaps it into the card after #3474); Oasis Spa sort toggle #3479 (closes #3463; session only, not saved); double sent buttons #3482 (closes #3478; client Net.luau SPACED and QUEUED entries, queue cap 8, Tackle and LaunchCannon drops print not warn); Secret cat effects #3480 and #3492 (#3470: `Effects/SecretStray.luau` haze on the model, beam from the server Folder "SecretBeacons" in ReplicatedStorage, Vector3Value per stray named by StrayId; catch pop above Mythical; glow colour starlight 226,214,255; inert until Gameplay's #3486 and the `secretCats` flag). Pictures for Derek in /mnt/project-files/Motion-FX-Agent/for-derek-2026-11-12/ (spa-sort-toggle-3463.png, secret-cat-effects-sketch-3470.png). Unseen in game: Secret effects, spa toggle.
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

