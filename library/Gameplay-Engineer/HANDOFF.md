# Gameplay-Engineer handoff (2026-11-11, ~23:00 UTC)

Written for the fresh project that takes over from Derek2's old one. Read `Gameplay Engineer.md` (this folder) for the role, and `notes/publish-rules.md` for the publish rules. This file is the latest state and wins wherever they differ.

## NO RESTARTS for now (Derek, 2026-11-11 21:10 UTC)
Lots of players are on. Merges still auto-publish to new servers, but no restart, countdown or migrate step until Derek lifts it. A change that needs a restart merges only if it is safe unrestarted, otherwise hold it and tell the coordinator. The restart steps below are for when he lifts it.

## Restarts (Derek2, 2026-11-11)
- Derek2: "do one restart after arcade is fixed and working and one after all issues". Warnings at 10 min, 2 min and 30 s (publish.yml `warn_players`).
- **Restart 1 is DONE.** The arcade redo #3345 (main c7df4347) went live at 16:37, and every server restarted at 16:47 (publish run 43054696819).
- **Restart 2 is DONE** (2026-11-11). #3335 (trait save v48) merged at 18:51 UTC. The restart publish (run 43083226473, main 2d7dcfc7) warned from 19:03 and every server restarted at 19:13 UTC. Players: 13 before the countdown, 8 at 45-53 s after, 9 at about 3 minutes after. The "Welcome Back Party" event (id restart-1111-1915) ran 19:15-19:25 UTC. swiftPaws5 was set true right after (flags run succeeded).
- **How to run the next approved restart** (same steps): read the player count (`curl -s "https://games.roblox.com/v1/games?universeIds=10773193456"`, field `playing`) and tell the coordinator; dispatch `publish.yml` on main with version_type=Published, restart_servers=true, warn_players=true; when the "Warn players in game" step starts, add a 10-minute `events.yml` event (action add, store live, id `restart-<MMDD-HHMM>`, start = restart moment + 1 minute, minutes 10); read the count again 30-60 s after the "Restart running servers" step finishes and send both numbers to the coordinator.
- **Gotcha: a dispatched publish can be cancelled before it starts.** publish.yml has `concurrency: publish` and GitHub keeps only one waiting run, so every finished main CI run (each fires an automatic publish) replaces a waiting dispatch. Wait until main has no queued `check` runs, then dispatch once.
- AUTO_PUBLISH=true and AUTO_RESTART stays unset. Merges auto-publish to new servers only. Never restart except by those two approved runs.
- Main's CI queue was over an hour behind today. A dispatched publish waited 32 minutes for a runner. Don't cancel other PRs' CI to speed it up.

## PRs (new project, claude/ branches unless noted)
Merged: #3368 Met the Owner badge (made through badges.yml, free), #3372 arcade cabinet spot, #3373 arcade background tile.

Armed after Review-QA-Agent's PASS, waiting on CI (the queue is slow): #3365 crates always answer (closes #3362), #3366 arcade feel (last part of #3359), #3367 Lost and Found (closes #3361), #3375 analytics field clean (closes #3374), #3376 Index Boards and Alley crate (part of #3349), and the adopted friend/ PRs #3357, #3337, #3311, #3310.

In review, not armed yet:
- #3382 money bags (#3360): a rich customer leaves a bag that waits 180 s, up to 3 bags, `ClaimRichTip(bagId?)`. Tier 5 cost goes 370M to 390M so Pace check 7 holds (Design-Agent agreed).
- #3383 arcade leaderboard reset and the `arcade_v1` funnel (#3378), stacked on #3366. The reset is a store rename (`CatCafe_LB_Arcade2`, `CatCafe_Arcade2`); paid plays, legend and day counters carry over, best score starts at 0.
- #3384 events for today's features (`title_set`, `tackle_shield`, `stray_call`), stacked on #3383.

#3092 away sender stays a parked draft (Derek).

## Next
- When #3383 is live, write the reset time on #3378 and tell Growth-Agent and the coordinator.
- When #3366 merges, close #3359.
- Money bags follow-up PR: tap any bag (send its bagId), HUD shows the total waiting, use Model-Agent's bag model from #3381 (`CatCafe_Prop_MoneyBag`, clone from ReplicatedStorage.Assets at RichTipAnchor, keep the placeholder as fallback) and a fade.
- #3349: the board and crate moves need an in-game look before it closes. The Ruins sign clips at the top of the sign (Derek).
- #3330 Swift Paws picture, traits (#3196, #3314) and Leave #3033 alone are unchanged from the old handoff.

## Gotchas
- **Config.spec** keeps an `expected` table of every top-level Config number (around line 360) plus a `known` table. A new Config number needs a row there AND in data-model.md section 17, or the spec fails with "not in data-model section 17".
- **Pinned save version.** RummageBin.spec and ProfileSchema.spec both pin `ProfileSchema.VERSION`. Bump both when the save version moves.
- **Stale uigate findings.** The uigate merge job reuses old shards, so re-running failed jobs on a stale PR repeats a stale finding (for example "desktop TipJar tap 134x34"). The fix is to merge main into the branch, push, get a re-pass and re-arm. Disable auto-merge before pushing to an armed PR.
- **Arming order:** Review-Agent passes the exact head, then `git ls-remote` to check the head, then draft false, then enable auto-merge (MERGE).
- **worldscan.mjs shim** doesn't wire `CollectionService:HasTag`, so camp baskets show as doubled clipping rows. Ignore them.
- **Barriers (#3351):** inner `*_Barrier` parts in area sets are removed at build. Their art piece gets CanCollide when it's solid, opaque and at least 1 stud tall. For QA (Review-Agent's note): check that newly solid art doesn't block stray spots, landing pads or walk-in rings.
- **Tackle shield:** for 300 s after joining (`Config.TackleShieldSeconds`), nobody can tackle you. Your own tackle ends it early. The chip is in TackleBar.
- **Quick Bait and Big Quick Bait share one timer** (the 1440-minute cap), on purpose. A refused size gets a toast saying so.
- **CI's luau-lsp is stricter than the local analyze.** It rejects `pcall(fn, args...)` when fn returns nothing (wrap it in a closure) and `tbl[key] == nil` when the value type is Model or Vector3 (write `not tbl[key]`).
- **UI timing changes** need their scene in `tools/cloudcheck/uigate-scenes.luau` updated or uigate fails.
- **Intro.luau keeps its own copy of the Index Board numbers** from Layout. Change both or Intro.spec fails.
- **decisions.md appends conflict between PRs.** Merge main in and keep both entries.
- **Analytics custom fields** go through `Util/FieldText.clean` (#3375). A comma or slash in a field made Roblox reject the event.
- **Review-QA-Agent cannot arm.** Arm after its PASS on the exact head, and disable auto-merge before any push to an armed PR.
- Never put player names, user ids or model ids in repo, PR or Library text. Secrets stay in repo secrets only.

## Local worktrees (lost with this container)
wt-arc, wt-feel, wt-crate, wt-lf, wt-lay, wt-ana, wt-arcbg and the main checkout on claude/rich-money-bags. Everything that matters is pushed.
