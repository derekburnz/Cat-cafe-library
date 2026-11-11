# Gameplay-Engineer handoff (2026-11-11, ~17:15 UTC)

Written for the fresh project that takes over from Derek2's old one. Read `Gameplay Engineer.md` (this folder) for the role, and `notes/publish-rules.md` for the publish rules. This file is the latest state and wins wherever they differ.

## Restarts (Derek2, 2026-11-11)
- Derek2: "do one restart after arcade is fixed and working and one after all issues". Warnings at 10 min, 2 min and 30 s (publish.yml `warn_players`).
- **Restart 1 is DONE.** The arcade redo #3345 (main c7df4347) went live at 16:37, and every server restarted at 16:47 (publish run 43054696819).
- **Restart 2 is still to do.** Run it once every PR below has merged.
  1. Merge #3335 (trait save v48) last. It's draft and unarmed on purpose.
  2. Dispatch `publish.yml` on main with version_type=Published, restart_servers=true, warn_players=true. Tell the coordinator before the countdown starts.
  3. **Player count (Derek2, 2026-11-11).** Record the live player count just before the countdown starts, and again 30 to 60 seconds after the servers come back. Send both numbers to the coordinator so we can see whether people leave. To read the count: `curl -s "https://games.roblox.com/v1/games?universeIds=10773193456"` and take the `playing` field (public API, no key). The countdown starts when the publish job's "Warn players in game" step begins. The restart ends when the "Restart running servers onto the new version" step finishes.
  4. After the restart, set `swiftPaws5` true with the flags workflow (action set, key swiftPaws5, value true). The key only appears in flags.yml once #3332 has merged.
- AUTO_PUBLISH=true and AUTO_RESTART stays unset. Merges auto-publish to new servers only. Never restart except by those two approved runs.
- Main's CI queue was over an hour behind today. A dispatched publish waited 32 minutes for a runner. Don't cancel other PRs' CI to speed it up.

## PRs (mine, on friend/ branches)
Merged today: #3346 Quick Bait cap (closes #3344), #3339 uigate baseline, #3343 tackle shield (closes #3342), #3313 trait core, #3351 area barriers (closes #3348).

Armed, waiting on CI (each was reviewed by Review-Agent at its current head):
- #3341 Day Cart buying stuck (closes #3340)
- #3353 Park willow clip (part of #3349)
- #3323 owner accounts off the leaderboards (closes #3321)
- #3306 decisions.md batch (docs only)
- #3332 Swift Paws 5 levels and the swiftPaws5 switch (closes #3317, part of #3330)
- #3302 owner /shout bubble and the owner check (closes #3301). /shout on live only works once this is published.

Held for restart 2: #3335 trait save v2, head 92acb96e, passed review. It bumps ProfileSchema.VERSION to 48, so it must not merge without a restart publish.

Other threads' PRs for restart 2: #3352 arcade leaderboard (waits on #3327), #3354 tab icons, #3355 Spa.

## Open issues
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
