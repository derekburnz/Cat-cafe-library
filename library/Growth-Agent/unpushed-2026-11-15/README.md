# Unpushed game-repo work (Growth-Agent, saved 12:25 UTC Nov 15)

`0001-*.patch` holds the Better on Every Device (Wed Nov 18 20:00 UTC) What's New rows and the UPDATE6 code. It was made on top of #4440, which merged at 11:51 UTC. Nothing was pushed, because of the CI freeze until 18:30 UTC.

To apply it, from the game repo (derekburnz/Cat-Cafe), after #4448 merges:
```
git checkout -b claude/device-update-rows origin/main
git am <path>/0001-*.patch
```
#4448 merged at 12:13 UTC. If the patch conflicts with its rows, keep both row blocks, newest first.
- Then open a PR, get a Review-QA pass and arm auto-merge by 16:00 UTC Wed Nov 18.
- Drop any row whose part does not ship. Gameplay-Engineer confirms by Tue 20:00 UTC.
- The full plan is in `launch-2026-11-18/better-on-every-device-launch-pack.md`.

## Scheduled reminders that die with this project (redo them in the new one)
- Sun 13:55 UTC onward: 3 New Worlds icon swaps (6H, 3H, 1H, 30 MIN, NOW).
- #4448 merged at 12:13 UTC, so no merge check is needed.
- 17:05 UTC: error read, comparing the "Failed to load sound: Requester does not have permission" count before and after the 11:02 UTC grant (for Motion-FX), and checking that the partyGuest warning is gone (for GE).
- 19:55 UTC group post. 20:05 UTC description. 21:00 UTC Secrets icons. 22:30 UTC sales read. 22:32 UTC #4436 decision.
- Mon 03:25 UTC Secrets post. 03:35 UTC description. GE flips secretAreas at 03:30 UTC.
- Mon 09:10 UTC: apply this patch.
- Nov 16 10:17 UTC: the read for Design. Nov 17 05:00 UTC: the #4307 touch read and the #4192 rerun.
