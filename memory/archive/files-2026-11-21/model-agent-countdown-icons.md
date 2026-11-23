---
name: model-agent-countdown-icons
description: STOPPED Nov 15 21:49 UTC (plain icons only for now). Countdown game icon sets (DIM style since Nov 14 21:33, files _Dim) for every update (Derek's standing process Nov 14), where they live and how to make the next set
metadata:
  type: project
---

Derek's standing process since 2026-11-14 16:23 UTC (Growth-Agent's run sheet `Growth-Agent/copy-2026-11-14/update-run-sheet.md`): the game icon carries an hourglass countdown badge from 24 h before every update. Steps: TOMORROW or 24H, 12H, 6H, 3H, 1H, 30 MIN, NOW! (green pill), then the update's plain icon. Growth-Agent swaps them; Model-Agent makes them.

Sets live in `/mnt/project-files/Model-Agent/icons-countdown-2026-11/<update>/` (512 and _1024, sheet.png, check_150.png; README lists names). Dim sets for Devices and 10 Secret Cats made 2026-11-15 (`cd.py devices_dim secrets_dim`). Made 2026-11-14: Outfit Packs 1H and Now, 3 New Worlds (7 steps and Plain), Devices Nov 18 (7), 10 Secret Cats Nov 21 (7, on the teaser icon), Rift Run Tue Nov 17 (7 and Plain, folder rift-run; Rift Run became its own update on Nov 14). Script `src/cd.py`: badge = purple hourglass plus red pill, drawn on a 1080 canvas over a base picture; keep the badge off the title.

STYLE CHANGE (Derek 21:33 UTC Nov 14, with a reference picture): use the DIM style, never the small hourglass badge. Whole icon dimmed, big centred white hourglass with yellow sand, cyan time badge at the bottom; files end in _Dim (outfit packs, rift-run, 3 New Worlds made). The 30 MIN outfit Dim icon went up 21:39 UTC.

Harvest Hollow dim set (7 steps) made 2026-11-15 in `harvest-hollow-2026-11-25/` (`cd.py harvest_dim`), handed to Growth.

STYLE CHANGE 2 (Derek 15:15 UTC Nov 15): no dim. The icon shows the update's own picture at full brightness with only a small hourglass plus hours chip in the top right corner ("don't make it big and shadow background"). 3 New Worlds set: `3-new-worlds-2026-11-15/small/*_Small.png` (6H, 3H, 1H, 30Min, Now), made by `src/small.py <out dir> TR` (self-contained, pastes the chip on a Plain_1024 icon). Use this style for later updates unless Derek says otherwise; handed to Growth 15:22 UTC.

STOPPED (Derek 21:49 UTC Nov 15, "for now stop using the hourglass icon's and just do the normal icons that look good I think they honestly pulled more traction"): no hourglass countdown icons for now, in any style. The game icon is the update's plain good-looking icon (the `Plain` files in each set). Do not make new countdown sets until Derek asks again. This overrides step 2 of the update release process.

**How to apply (only if Derek brings countdowns back):** for each new update make the plain icon first, then the 7 steps, at least a day before the countdown starts. See [[model-agent-poster-queue]].
