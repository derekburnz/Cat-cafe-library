# Tonight's restart checks (Tue Nov 17 2026, 20:00 UTC, Better on Every Device)

## By 18:00 UTC (last merge for the build)
- Every PR due tonight merged: #5066 (in, 10:51), #5075 first bait wait, #5076 What's New row, #5077 Park finder (off), #5078 park_left, #5079 tomorrow card (off), #5080 unused models, #5081 Pal Day hearts, #5082 v8 steps, #5083 PalDayDue. Any still open at 18:00 waits for the next publish, not the restart.
- Only one flag PR armed at a time (LiveFlags.spec count). #5079 adds tomorrowCard (count 45 on main).
- No ProfileSchema.VERSION bump on main (Harvest save 51 rides Wednesday, not tonight).
- Main CI green on the final merge.

## By 18:30 UTC (live check, 90 minutes before)
- Latest "publish after a main check" run green on the final main SHA; note the run number and the new place version.
- Flags workflow "show": rankUpRightAway on (12:22), storeRework as planned at 14:00, palDay off until after Wednesday, fxAfterLoad state as GE set it, new keys (tomorrowCard, parkFinder) off.
- If CI or publish is queued: cancel queued PR checks (never Sync's speed-up PR) and dispatch publish.yml on main by hand.

## 19:55 to 20:00
- Growth: @everyone group post copy ready; restart banner says admin events come right after.
- CCU just before (games.roblox.com/v1/games?universeIds=10773193456, field playing).
- Derek starts the restart. Never onto an old build: compare the published place version with the 18:30 note.

## After the restart
- CCU 30 to 60 s after. Admin events run (storm then bowl, per the admin event rules).
- First 30 minutes: in-game bug reports and server errors, no kicks for "please rejoin" (no save bump tonight, so there should be none).
- Phones: Water Park ride at 15 Hz still smooth enough (Sync's #5066 read).
- Tell Derek one line when it is confirmed live.
