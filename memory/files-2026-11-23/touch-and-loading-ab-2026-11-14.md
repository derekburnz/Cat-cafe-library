---
name: touch-and-loading-ab-2026-11-14
description: Nov 14 touch-device leave read (#4307, #4299, #4310) and the loading screen 50/50 A/B (#4314) plan and owners
metadata:
  type: project
  modified: 2026-11-14T21:20:01.775Z
---

Touch leave read (Derek priority 21:07 UTC Nov 14), issue #4307, chart Growth-Agent/touch-leave-2026-11-14/touch-vs-computer-2026-11-14.png (ignore its memory panel: health_check memory is game memory in use, not device RAM, per GE). 14 days to Nov 13: session phone 9.7 / tablet 14.5 / console 14.6 / PC 18.6 min; FPS 49/53/54/86; still wait >10 s before intro phone 32% vs PC 12%; early leavers stuck near first stray (quit_scene catch_prompt) phone 5.9%, tablet 5.4%, PC 0.3%; cat bolts 19% touch vs 13% (#4299). Design: touch catch button; GE: load, auto Low performance mode, free tutorial catch below Tier 2 on touch/console (#4310, freeCatchPads). Read before/after #4310 by device once live.

Loading screen A/B (Derek 21:18 UTC Nov 14), issue #4314: ConfigService key loadingScreenArm on/off (GE, like IntroModeService), Design does cute screen with new-update cards (mock to Derek first). Telemetry ab_loading (arm, step joined..played_5m, device). Growth creates Creator Hub Experiment loading_screen_nov14 50/50 once live; first read 48 h; keep per device if on beats off by 3+ points at 2 m and 5 m without worse 30 s.

**Why:** Derek wants per-device evidence on what keeps phone/tablet players.
**How to apply:** split reads at publish times (#4199, #4253, ad start 18:00 UTC Nov 14). See [[funnel-changes-2026-11-14]].
