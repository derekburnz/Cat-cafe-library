---
name: tutorial-skips-2026-11-20
description: Nov 20 read of how many players skip the intro and tutorial scenes by device; led to noIntro on at 11:48 UTC
metadata:
  type: project
---
Derek asked Nov 20 11:31 UTC whether the tutorial scenes are worth removing. Read (Nov 18 to 20 UTC, short 3 shot intro, version 11): 37% skip the intro on first play (phone 42%, tablet 31%, computer 39%, console 14%) after about 4.4 s, half during shot 1. 16% of new saves never see a first shot; phones wait 11.9 s before the intro and 487 players quit at intro_start against about 47 during the shots. First bait cutscene skipped by 78%. Tip scenes skipped 27%.

Call: remove. Design switched noIntro on 11:48 UTC Nov 20. Growth owes the before and after by device (loaded to first_move loss and seconds, under 60 s bounce).

**Why:** the wait before the intro loses more players than the scene holds.
**How to apply:** write-up at Growth-Agent/tutorial-skips-2026-11-20/tutorial-skips.md. Events: intro_skip (first play skips, value = seconds watched, field 3 device), first_scene (device, value = wait seconds), intro_cutscene, quit_scene, first_bait_cutscene, tip_shown. The dashboard cannot compare skippers with watchers per player. Query filters must be one at a time and sequential.
