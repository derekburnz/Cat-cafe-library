---
name: sync-agent-new-project-2026-11-17
description: Sync-Agent state in the remade project (Nov 17): memory import done, instructions file path, PC Remote Control running, folder copy
metadata:
  type: project
  modified: 2026-11-17T12:21:25.629Z
---
- 2026-11-17 12:20 UTC: Sync-Agent imported the old project memory (library `memory/project-memory.md`) as 121 topic files plus a merged MEMORY.md index. Files over 4 KB were kept in full (word for word).
- Project instructions word for word: `/mnt/project-files/setup/project-instructions-current.txt` (same as library `memory/project-instructions.md`). Coordinator pastes it into the project box.
- PC Remote Control running from 12:17 UTC on DESKTOP-DFOGFG7, folder `C:\Users\Derek\Downloads\catch a cat cafe` (Derek asked 12:15 and 12:21 UTC). Sync-Agent owns all PC Studio tests; other threads send test jobs to Sync-Agent. While RC runs, Sync's folder tools are withheld.
- Library thread folders (Coordinator, Setup, the 7 role folders; not Archive) copied into `/mnt/project-files/<Thread>/` with cp -n.
- At 12:20 UTC #5066 #5067 #5069 to #5073 were merged; main publish green on 2b3cb5f.
**Why:** next Sync-Agent or coordinator needs to know what is already done after the remake.
**How to apply:** do not re-import memory; route PC test jobs to the Sync-Agent thread. See [[update-release-process]].
- 14:31 UTC Nov 17: computer use for Roblox Studio granted to Sync-Agent's thread (not to the RC session). Studio Test menu > Controller Emulator makes Gamepad1 connected. Derek 14:53 UTC: "don't use gamebar", then "request again to close it": Game Bar access only to close it when it pops over Studio (it appears when the emulator starts); never use it otherwise. Granted 14:54 UTC.
- Derek 14:18 to 14:30 UTC: test controller (#4224, #2871), 2-player areaOnly (#5027, set Clients and Servers to 2 yourself) and owned-pass reads (#5070, via test override) in Studio yourself; no longer wait on him.
- Derek 20:38 UTC Nov 17 (standing): "allow always full access no need to ask again" for the PC. Sync requests Studio (and Roblox Player when needed) computer use whenever a queued test needs it, without asking him first; grants still lapse after 30 min idle and need his press on the device prompt.
- 21:20 UTC Nov 17: Roblox Player (live game) clicks only land as mouse_move, then left_mouse_down, short wait, left_mouse_up; a plain left_click does nothing. The Claude desktop window can pop in front; call computer_open_application "Roblox Player" before each batch. Keys (W to walk, U toggles Upgrades) work.
- 02:25 UTC Nov 18: NEVER call computer_open_application for Roblox Studio while a QA place is open: it launched a new Studio and the open QA Play Solo process ended (unsaved build lost). Just screenshot and click; minimize the stray start-page window instead. Device Simulator is greyed out during Play: turn it on in Edit mode, then start Play.
- 03:51 UTC Nov 18: follower go-live done by Sync-Agent. restart-servers run 44231857907 (dispatched 03:38, servers on 98009a9d at 03:49:45), flags run 44233252484 catFollower=true 03:51:11. CCU 17 before, 18 after (Growth reads CCU in Chrome; container can't reach games.roblox.com). Harvest fold Studio run reminder dropped: fold merged Nov 17, nothing to test.
- 05:40 UTC Nov 18: Studio trap: setting ReplicatedStorage attribute LiveFlag_X does NOT switch the server (server reads LiveFlagService.on; attribute is client copy). Use the Debug flag override for server switches in Studio. No MicroProfiler API by code; split frames by engine phase instead.

- Nov 18 16:30 UTC #5269 freeze: not streaming. Cannon anchor lets go at CannonLaunchSeconds 3.75 s but feet touch at CannonTouchdownAt 3.5 s, so 0.25 s + one-way ping hold. At lag 1.0 repeat visits fall through (pad streamed out). Results in qa-2026-11-15\5269-freeze\. Sent to GE for #5278.
- Nov 18 #5274: cheapTiers/oneLadderRow/noRankOpens/foodByRarity passed and on; kingCatInfo chip overflowed (fix in #5279). #5277 passed; luresUsed 0->1 is autoFirstBait (#4452), intended.
