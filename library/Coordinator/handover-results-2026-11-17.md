# Studio results that landed during the handover (2026-11-17 11:55 UTC, Sync-Agent via the PC Remote Control session)

## fxAfterLoad: PASS, it can go on
Main cf036f497, phone tier and touch HUD, streaming on, fresh bowl-first save, 3 joins per mode, medians OFF to ON:
- Loading screen gone 8.16 to 7.80 s; first bait card 21.25 to 20.85 s; client_load 7.9 to 7.6 s; join to loaded 7,934 to 7,668 ms.
- After the screen lifts: cats posed and moving (79 of 79 parts), camera Custom, 8 customers walking.
- Pal Day gift card "Pal Day gift! Again tomorrow." shows at 2.2 to 2.7 s under the loading screen in all 6 joins (also on main 2b3cb5f50 with #5072). Solo Play has no pal; the hearts could not be seen (3D view black).
- RANK UP glow when joining ready to rank up: OFF glow at 10.1 s; ON without #5073 no glow (the bug); ON with #5073 glow at 9.9 s. #5073 is in main 2b3cb5f50, so fxAfterLoad can be switched on (then tell Growth the minute, close #5068).
- 0 console errors.

## #5070 (join pass lookups 8 at once): PASS
Join to "[CafeService] ... loaded" on main 2b3cb5f50: 3,077 / 3,139 / 2,812 ms, median 3,077 ms (before 8,130 ms). Gap: this Studio account owns no pass, so "owned passes read true" is untested (needs an account that owns a pass).

## Open bug: first bait cutscene and frozen camera (issue derekburnz/Cat-Cafe#5074)
On a fresh bowl-first save the first bait cutscene did not play (telemetry `first_bait_cutscene` "none") and the camera stayed Scriptable, frozen 20+ s after Tame, with a script and with a real click on Tame. Same with fxAfterLoad OFF and ON, so not the switch. It may come from the Debug `baitReady` shortcut the test used: check on a real first bait.

PC result file (only on Derek's PC): `qa-2026-11-15\fxafterload\results.txt`.
