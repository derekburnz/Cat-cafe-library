# Laptop-Tester handoff (2026-11-11, written when Derek moved to a fresh project)

## PC setup
- Desktop DESKTOP-DFOGFG7, folder `C:\Users\Derek\Downloads\catch a cat cafe` (game repo in `Cat-Cafe\`). A Remote Control session there has Studio, git, files and Claude in Chrome (Creator Hub, Ads Manager). Screen control (Roblox Player) only after Derek grants it; it was denied for long stretches.
- Start or reach it: `start_remote_control` with a message id from the Laptop-Tester thread and `instructions`. A second call with new instructions reaches the running session. If parked, it restarts when Derek next writes in the thread.
- Studio places: `cat-cafe-dev-3144.rbxl` (older main) and `Documents\cat-cafe-dev-live-10ee7e012.rbxl` (main 10ee7e012). Never test in the real place. Studio profiles are fresh each Play ($850, 1 cat, Tier 1, owner test mode).
> **2026-11-12 02:32 UTC (Derek):** everything that was in `Documents` on the desktop PC (DESKTOP-DFOGFG7) was moved into `C:\Users\Derek\Downloads\catch a cat cafe\`. Use only that folder going forward. `Documents` paths in this file are old; the exact new subfolder names are not checked yet.
- Studio limits: no gamepad, owner test mode skips carry and checks the caught cat in at once, Party Guest badge does not award in an unpublished place, trade needs Test > Clients and Servers with 2 players.
- Starter text for a new PC session: `/mnt/project-files/laptop-tester/pc-session-starter.txt` (live 499+ checklist) and on the PC `Downloads\catch a cat cafe\remote-session-starter.txt`.
- Shared Google Doc "Claude communication" (`1eXJ9z_W70tsK2cfj5QLhKZvK5MH16ytDsMNMHTf_ne8`) is a message board: jobs under JOBS, replies under PC REPLIES. Currently cleared.
- Safety: the RC session will not do outward actions (Creator Hub saves, uploads) that reach it only via the coordinator. Get Derek's own words in the thread, then forward them.

## Test flows
1. Studio pass of a PR or main: unsaved dev copy from main (rojo build, Assets folder synced), Debug hook `game.ServerStorage.CatCafeDebug:Invoke(...)`, per-frame script logs and position numbers as evidence. Screen capture only in Edit mode.
2. Live checks (build 499+): fresh Roblox accounts that Derek or the friend sign in. The checklist: Alleyway catch (card names the cat, menu arrow), codes UPDATE1 and 500VISITS once each, first bait bowl walk-in, carry banner clears after a drop, bag cat can be put down (#3145), loading screen, rescue bars, trade asks while carrying (2 accounts), tackle lesson never in the Alley, Daily Treat only after the second cat, second cat at night shows the sunrise lines on goal card and tutorial strip, Party Guest badge, Cat Arcade (gamepad A presses once), Rummage Bin.
3. Creator Hub reads (Claude in Chrome): Monitoring > Error Report with a Toronto-time range; skip known items (analytics flood, mesh fetch, PBR, ClaimAchievement, Infinite yield). Rows show no script path or line.
4. Ads Manager read (read-only): campaigns "CCC 18+ Plays Nov 10" and "CCC 18+ Engagement Nov 10". Last read 2026-11-11 ~13:45 UTC (28 days): Plays 13.71 credit, 66,066 impr, 1.8% CTR, 1,172 clicks; Engagement 7.89 credit, 16,685 impr, 2.0% CTR, 337 clicks; all campaigns 52.50 USD + 21.60 credit, 359.6k impr, 142 plays, 18.3 h. Per-ad plays lag up to 48 h. 7 screenshots stay on the PC in `Documents\cat-cafe-library\library\Research-Agent\ads\2026-11-11\` (Derek said do not push them).

## Results 2026-11-11
- PASS in Studio: #3144 walk-in circles (all stations, menus reopen, bait bowl 2 keeps its button, no console errors; cannon flights land 18-29 studs outside the circle, stepping in still opens the menu), codes, Cat Arcade payouts and Space, Alleyway catch.
- Errors (24 h): no server crashes; V498 "AnalyticsService: too many events" x396 (the 403 spike at 03:30 UTC); sound sheet CatCafe_Sheet_Late.ogg (asset 104681497739384) "no permission" x2; rate-limit drops (InviteCard, Tackle, ClaimAchievement, StationOpened, MuseumDonate, Spa); non-owner /event correctly refused; client asset-fetch noise (mesh, HSR, PBR).
- Game description: controller line added and read back.
- Merged: #3241 (gamepad alley text), #3256 (tutorial strip sunrise line). Open: #3309 (Clock spec, auto-merge on; UI gate red from main's Tip Jar).

## Still open
- Live 499+ checks above (need Derek or the friend).
- Intro shot 2 "Every area starts at a safe camp" shows flat orange ground (Derek saw it in Studio; shared/Intro.luau ~line 628, IntroController campReady/lateStream; suspects #3168, #3155/#3156, #3109).
- Home video: Derek swaps it himself with the music version (`Animation-Engineer/video/CatCafe_HomeVideo_WithMusic_v2_27s.mp4`). Silent video asset 94859169547939 is approved and live; 1 of 3 uploads left until Dec 9; there is one video slot.
- #2996 (upgrade price): `upgrade_bought` averages only (buy 2 to 3 = 112.7 s); recheck 2026-11-13 after #3253 (merged) has live data.
- Telemetry flood: Gameplay-Engineer to throttle the V498 events.
- Sound permission for CatCafe_Sheet_Late.ogg: Sound-Agent.

## Derek's rules (2026-11-11)
Never stop while open issues remain; never wait for "continue"; questions only through the coordinator, one short line; throttle GitHub; no live server restarts; no video uploads without him; "leave ads".
