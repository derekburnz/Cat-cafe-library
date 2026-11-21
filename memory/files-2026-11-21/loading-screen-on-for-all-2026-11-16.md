---
name: loading-screen-on-for-all-2026-11-16
description: Derek turned the loading screen on for everyone 2026-11-16 11:25 UTC; A/B loading_screen_nov14 finalized with the on arm; GE building skip button and hold-until-scene-ready
metadata:
  type: project
  modified: 2026-11-16T11:22:09.210Z
---

Derek 2026-11-16 11:19 UTC: "turn it all on I don't care, watch stats after". Done: flags.yml set loadingScreen=true (run 43856809016) and experiment loading_screen_nov14 finalized in Creator Hub with variant "on" rolled out to all (about 11:25 UTC). Nov 15 split before that: on 28 joined (64% reach 1 min, 43% reach 5 min), off 39 (49%, 31%), too small to call; only 7 of 28 "on" players logged ab_loading_seen, 2 to 3 seconds up.
Derek 11:21 UTC: loading screen goes first for all players, extremely quick on fast PCs, a Skip button, intro scene ready by the time they skip. Gameplay-Engineer builds it.
Read scheduled Tue Nov 17 12:00 UTC (Nov 16 data). A/B is gone, so compare before and after, not arms.

**Why:** Derek stood around waiting for the scene on new accounts and saw no screen.
**How to apply:** do not claim a causal lift; split reads at the GE publish. See [[funnel-changes-2026-11-15]].

Update 12:40 UTC Nov 16: everyone-sees-it screen with Skip live in place v752 (#4781, about 12:20 UTC). #4784 live in v754 (about 12:37 UTC): events client_load (seconds join to world ready; device, load bucket, first or back) and client_fps (avg FPS; device, mark m1/m3/m10, low or std plus :q quality). client_load is only reliable from the place version after #4787; client_fps is good from v754. Check analytics.sh has rows for both before the Nov 17 read (add a PR if not).
Update 13:08 UTC: #4787 live in v757 (about 13:07 UTC): read client_load only from v757 on; client_fps right since v755. Devices are phone, tablet, pc, console. analytics.sh had no client_load or client_fps rows at 12:40 UTC, so the Nov 17 read needs a small PR adding them (or read them by hand in Creator Hub custom events).
- Tue Nov 17 reads: add to #4857 client_fps by device and mark, share of phone reports under 30, 30 to 45, over 45 FPS, perf_suggest shown and accepted (phone sessions). Fields: client_fps m1/m3/m10 (marks).
- Home thumbnails/icon upload plan Tue Nov 17 20:00 UTC (Derek OK 15:22 Nov 16): B is v2 (no plus). Derek 17:11: A and D must use Roblox's default bacon avatar; HOLD A and D until Model-Agent sends new files and coordinator sees the new contact sheet. B, C, E and the icon go as planned. Hold changes until Nov 24.
- Creator Hub URLs (universe 10773193456, place 119569792798199): .../places/119569792798199/thumbnails (Home Page and Experience Detail Page tabs), .../places/119569792798199/icon, .../places/119569792798199/videos, .../game-details (Genre confirmed Simulation 2026-11-16). Uploading needs the files on the PC (container cannot send files to the PC browser; GitHub write via proxy blocked; folder access prompt denied): route = Sync-Agent puts files in the PC cat-cafe-library-sync folder via library PR, then Chrome file dialog.
