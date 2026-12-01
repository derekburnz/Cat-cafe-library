---
name: gameplay-engineer-2026-11-24
description: GE switch minutes and fixes Nov 24 UTC (richAxes, tabletView, secretWild, spawn_left, picnicFlow)
metadata:
  type: project
---

Nov 24 UTC (Derek's asks): richAxes ON 02:03:34 (#5692/#5693: StudsOffsetWorldSpace is in the adornee's axes, so rich tip bubbles on turned plots drew at the mirrored table; root of #5582/#5654 too). tabletView ON 02:04:39 (#5696/#5701: touch 4:3 FOV 80, 16:10 ~75; client_fps field 3 ':v80'). secretWild ON 02:30:41 (#5694/#5695: wild and rescue Mythical rolls turn Secret 1 in 6, so Secret = 1/5 of Mythical; bait/food odds unchanged). fpsBucket ON 18:01:03 Nov 23 (read 45-60 and 60+ together).

Publish 03:39:26 UTC Nov 24 (run 45320863978) carries #5706: a player already leaving logs free_start spawn_left, not spawn_gone, so spawn_gone drops from that minute (no comparing across it). picnicFlow ON 03:40:48 UTC (#5707/#5708): a missed picnic cat stays seated (catch_finish calm_miss now includes picnic misses), a carrier near their own blanket checks in at camp, and each catch toasts what sits down next. #5710 "an Epic" wording passed review, auto-merging. Older: [[gameplay-engineer-2026-11-22]].

Publish 15:01:43 UTC (run 45420401103; the 14:10 one failed on a Roblox smoke test timeout): offlineAuto ON 15:03:48 (#5714: Welcome back pay banked at the card; offline_claim field 2 tap/auto; daily_treat field 1 = day). tier3Pointer ON 15:03:00 (#5715: GE #5717 logic shared/Tier3Pointer + Tier3PointerController -> Motion-FX Effects/Tier3PointerFx.point #5716, Design caption #5718 via UI.tier3Pointer; logs tier3_path coins_picnic/coins_cat).
