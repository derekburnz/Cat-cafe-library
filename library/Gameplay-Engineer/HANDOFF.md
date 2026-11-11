# Gameplay-Engineer handoff (2026-11-11, ~19:15 UTC)

Written for the fresh project that takes over from Derek2's old one. Read `Gameplay Engineer.md` (this folder) for the role, and `notes/publish-rules.md` for the publish rules. This file is the latest state and wins wherever they differ.

## Restarts (Derek2, 2026-11-11)
- Derek2: "do one restart after arcade is fixed and working and one after all issues". Warnings at 10 min, 2 min and 30 s (publish.yml `warn_players`).
- **Restart 1 is DONE.** The arcade redo #3345 (main c7df4347) went live at 16:37, and every server restarted at 16:47 (publish run 43054696819).
- **Restart 2 is DONE** (2026-11-11). #3335 (trait save v48) merged at 18:51 UTC. The restart publish (run 43083226473, main 2d7dcfc7) warned from 19:03 and every server restarted at 19:13 UTC. Players: 13 before the countdown, 8 at 45-53 s after, 9 at about 3 minutes after. The "Welcome Back Party" event (id restart-1111-1915) ran 19:15-19:25 UTC. swiftPaws5 was set true right after (flags run succeeded).
- **How to run the next approved restart** (same steps): read the player count (`curl -s "https://games.roblox.com/v1/games?universeIds=10773193456"`, field `playing`) and tell the coordinator; dispatch `publish.yml` on main with version_type=Published, restart_servers=true, warn_players=true; when the "Warn players in game" step starts, add a 10-minute `events.yml` event (action add, store live, id `restart-<MMDD-HHMM>`, start = restart moment + 1 minute, minutes 10); read the count again 30-60 s after the "Restart running servers" step finishes and send both numbers to the coordinator.
- **Gotcha: a dispatched publish can be cancelled before it starts.** publish.yml has `concurrency: publish` and GitHub keeps only one waiting run, so every finished main CI run (each fires an automatic publish) replaces a waiting dispatch. Wait until main has no queued `check` runs, then dispatch once.
- AUTO_PUBLISH=true and AUTO_RESTART stays unset. Merges auto-publish to new servers only. Never restart except by those two approved runs.
- Main's CI queue was over an hour behind today. A dispatched publish waited 32 minutes for a runner. Don't cancel other PRs' CI to speed it up.

## PRs (mine, on friend/ branches)
Merged today: #3346 Quick Bait cap, #3339 uigate baseline, #3343 tackle shield, #3313 trait core, #3351 area barriers, #3353 Park willow clip, #3323 owners off the leaderboards, #3302 owner /shout bubble, #3341 Day Cart. Other threads' #3354 tab icons, #3355 Spa and #3327 also merged.

Also merged later on 11-11: #3306 decisions.md batch, #3332 Swift Paws 5 levels and the swiftPaws5 switch (closes #3317, part of #3330), #3358 arcade leaderboard (replaced #3352, now closed). All of these went live with restart 2.

#3335 trait save v2 merged 18:51 and went live with restart 2.

Held for the new project's reviewer: #3357 (closes #3356), draft. It adds ", then a 10-minute event!" to the restart warning. Review-Agent's thread was deleted before it could review it. Text only, safe for old servers.

## Open issues
- **#3362 crate open "That didn't go through. Try again!"** (Derek2, ~19:00): the client waits 2.5 s for CrateResult. The server drops a rate-limited (3/s) or profile-nil OpenCrate with no answer, and a lagging server can answer late. Fix: always answer, longer wait, make a late result still reveal.
- **#3361 Lost and Found (Sewer) partial claim** (Derek2, 18:45): a claim sometimes doesn't take everything. Check claim caps, the remote rate limit and a stale client list.
- **#3360 rich customer money bags** (Derek2, 18:44): the rich-customer timer sometimes starts below full. Redesign so a rich customer leaves a money bag with its own full-length timer, collected by tapping it (server-checked). Bags aren't saved. Needs a short design pass first (bag length, how many at once).
- **#3359 Cat Arcade follow-ups** (Derek2, 18:43): move the cabinet so its ring is clear of the spin wheel, a cat-themed game background, starting speed 2x with a much faster ramp, and a smoother circle (per-frame, time-based). The leaderboard part (#3358) is live since restart 2; check it in game.
- **#3349 clipping.** The willow part is fixed in #3353. Derek's "ruins sign" part is still open: a world scan finds nothing overlapping any Ruins sign, so it needs a screenshot or the spot from Derek. There's also a minor Alley crate, 0.33 studs into the MusicShop.
- **#3330.** Swift Paws needs a running-cat picture drawn and uploaded. The wording is done in #3332.
- **Traits (#3196, #3314).** Still to do: the trait UI and effects, showing the trait in the trade window, and wiring MysticPool. The `traits` flag stays off until those are in and the Pace gate passes.
- Leave #3033 alone.

## Gotchas
- **Config.spec** keeps an `expected` table of every top-level Config number (around line 360) plus a `known` table. A new Config number needs a row there AND in data-model.md section 17, or the spec fails with "not in data-model section 17".
- **Pinned save version.** RummageBin.spec and ProfileSchema.spec both pin `ProfileSchema.VERSION`. Bump both when the save version moves.
- **Stale uigate findings.** The uigate merge job reuses old shards, so re-running failed jobs on a stale PR repeats a stale finding (for example "desktop TipJar tap 134x34"). The fix is to merge main into the branch, push, get a re-pass and re-arm. Disable auto-merge before pushing to an armed PR.
- **Arming order:** Review-Agent passes the exact head, then `git ls-remote` to check the head, then draft false, then enable auto-merge (MERGE).
- **worldscan.mjs shim** doesn't wire `CollectionService:HasTag`, so camp baskets show as doubled clipping rows. Ignore them.
- **Barriers (#3351):** inner `*_Barrier` parts in area sets are removed at build. Their art piece gets CanCollide when it's solid, opaque and at least 1 stud tall. For QA (Review-Agent's note): check that newly solid art doesn't block stray spots, landing pads or walk-in rings.
- **Tackle shield:** for 300 s after joining (`Config.TackleShieldSeconds`), nobody can tackle you. Your own tackle ends it early. The chip is in TackleBar.
- **Quick Bait and Big Quick Bait share one timer** (the 1440-minute cap), on purpose. A refused size gets a toast saying so.
- Never put player names, user ids or model ids in repo, PR or Library text. Secrets stay in repo secrets only.

## Local worktrees (lost with this container)
wt-cart, wt-tackle, wt-potcap, wt-walls, wt-clip, wt-tipjar, wt-board, wt-swift, wt-dec, wt-base, wt-trait, wt-tcore, wt-shout and others. Everything that matters is pushed to the friend/ branches above.
