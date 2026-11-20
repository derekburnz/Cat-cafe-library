# Harvest Hollow fold: Review-QA test plan (Wed Nov 18 2026)

Stack: #4382 service <- #4397 world <- #4401 pie <- #4420 cats <- #4428 strays <- #4433 reward <- #4439 owned; #4401 <- #4435 board.
Latest passed heads (Nov 17 12:56 UTC): owned #4439 at e6e2fd555 (closed Index note, economy x3, main merged, count 46, #5089 regrow spots, arch moved to (-21, 55)), board #4435 at 88d0a21a3 (main merge SAME_CODE). #5079 tomorrowCard is in main now, so the fold count is 46. UPDATE 15:12 UTC: #5109 adds cannonCue to OFF_BY_DEFAULT (main 46), so the fold (plus harvestPieLow) must count 47; #4439 needs a main merge that resolves the LiveFlags spec to 47.
Passed heads: owned #4439 at 2af256e4a, board #4435 at 6deb671d1. Save 50 to 51. Adds switch harvestPieLow; harvestHollow is an on-by-default kill switch, area opens on its dates (Nov 25 to Dec 6).

## Timeline (UTC)
- 13:00 GE folds the stack into harvest-service, merges main in, pushes one head for #4382.
- 13:00 to 14:30 Review-QA: SAME_CODE plus count checks below. Sync: Studio run on the fold head.
- by 17:00 #4382 merged to main as one merge. Publish green, place version recorded.
- by 18:30 update confirmed live (publish run, new place version, Harvest code in the published build).
- 19:49 to 20:00 restart (Derek), admin events after it, CCU before and after.

## 1. Pre-check result (done Tue Nov 17 12:30 UTC, main 2b3cb5f5)
Both tops (#4439, #4435) merge with main except tests/specs/LiveFlags.spec.luau (the OFF_BY_DEFAULT count line). Expected; fix = main's count plus 1 for harvestPieLow.

## 2. SAME_CODE on the fold head
```
git fetch -q -f origin pull/4382/head:fold pull/4439/head:owned pull/4435/head:board main
git diff --stat origin/main...fold          # no src/server/Vendor/ changes
git merge-tree --write-tree origin/main fold  # clean
# code in fold must equal owned + board, apart from merge resolutions:
git diff owned fold -- games/cat-cafe/src games/cat-cafe/tests | grep -E '^[+-]' | grep -v '^[+-]{3}'
git diff board fold -- games/cat-cafe/src | grep -E '^[+-]'   # only owned-side lines
```
Pass when the only differences are: main's own changes, the LiveFlags.spec count, and Scenes.close keeping the harvest lines (no HeldToy).

## 3. Count and save checks
- LiveFlags.spec OFF_BY_DEFAULT = count of keys in main's OFF_BY_DEFAULT plus 1 (harvestPieLow). Recount from the file, do not trust the handover number (43 on Nov 17 05:20).
- No other flag PR armed at the same time (two armed flag PRs turn main red).
- ProfileSchema.VERSION 51 on the fold, 50 on main. No other PR bumps VERSION before the restart.
- UIController update list copies every new PlayerState field the Harvest UI reads (grep `(state :: any).` in the new UI files against UIController).
- Catalog: grep `flag = "` for any retired key.
- CI on the fold head green, including the full uigate.

## 4. Studio run on the fold head (Sync drives; dates moved in the dev copy)
1. Fresh save and an old v50 save both load; old save migrates to 51, no console errors.
2. Arch trip lands on the spawn; +40 shows once a day; Home from the area goes home.
3. Set is solid: no gaps under stall, board or pumpkins; arch at (-21, 55) clear of lamps and benches and not over the Spin Wheel pill from the cannon pad.
4. Pumpkin hides when picked and regrows; a soil mound and shoot with a filling ring shows while it regrows (#5089). "+N pumpkins" toast shows (open item from Nov 17 run).
5. Tier 2 player nets a harvest stray; Tier 1 cannot catch there; a caught cat with no camp goes home within about 1 s; a recaught stray gives no double pumpkins.
6. HarvestPieCount rises within 30 s of a harvest catch; "baked" toast at 8/8 (open item); reward owed once to each helper; pie gives exactly 1 spin.
7. Board: pie and count shown, a pin shows with your avatar within 1 s, second pin inside 10 s is grey; pin from outside the area ignored; prompt works from both sides (open item).
8. Stall buy (Studio test purchase only, never Robux): decor piece in the Decor window, hat on the Style tab, shows after rejoin.
9. Dusk clears strays and sweeps players home.
10. With harvestHollow false the arch and area are gone and nothing errors (kill switch works).

## 5. QoL line (UI parts)
1 Phone: uigate ThankfulBoard, ThankfulNotes, HarvestStall on smallphone and desktop. 2 Responsive: board pin under 1 s. 3 Pop-ups: harvest toasts gated while Store is open. 4 Cues: unaffordable Stall items grey, claimable reward highlighted. 5 Wording: Stall text says exact contents and prices; Index page note.

## 6. After live
- Publish run green, place version noted, flags workflow "show" read: harvestHollow on, harvestPieLow as intended.
- First 30 min after restart: no new server errors in the bug reports; joins with old saves not kicked.
- Rollback: set harvestHollow false (kill switch). A save rollback is not possible after 51 ships, so a code fix rides forward.
