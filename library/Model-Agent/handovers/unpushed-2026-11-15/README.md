# Unpushed game repo work, saved 2026-11-15 12:15 UTC

Three sets of local commits that were held back by the push hold (no pushes to `derekburnz/Cat-Cafe` before 18:30 UTC on Nov 15 unless they were for the 20:00 update). Each is a git bundle. Whoever picks this up pushes them after the hold.

How to apply one, in a clone of the game repo:

```
git fetch origin
git fetch <path>/<name>.bundle <branch>:<branch>     # brings the commits in under the same branch name
git push -u origin <branch>
```

| Bundle | Branch | PR | What it holds | After pushing |
|---|---|---|---|---|
| `dragon-hoard-chest-merge.bundle` | `claude/dragon-hoard-chest` | #4419 (reviewed, armed) | 7f2dec27b: main merged in, manifest and gates in main's order with the Hoard Chest row appended. Needs main at 907c98a02 or later. | Tell Review-QA about the merge commit. If main moved again and it conflicts, redo the merge the same way (take main's `manifest.json` and `gates.md`, append the `CatCafe_Camp_Castle_HoardChest` entry and row, bump the asset counts by one). |
| `cherry-grove-blockout.bundle` | `claude/cherry-grove-blockout` | #4423 (ON HOLD, do not arm) | eaff71fe6: the three falls split into `CatCafe_Cherry_Set_005_Waterfall_Water` (Motion-FX asked, for their PR #4446). 50a06a430: third look pass on the pagoda, tea house, koi and Wishing Tree. 27,054 triangles, 1,987 parts, zfight 0, 16 cat spots clear. | Tell Motion-FX the waterfall part is up. #4423 stays on hold until Derek gives the area a date. |
| `new-worlds-polish.bundle` | `claude/new-worlds-polish` (new, from main 907c98a02) | none yet | e4dbf7b10: 64 painted confetti dots on the Water Park's Ride Row asphalt (`waterparkset._ground`). Paint only, 155 cat spots clear, zfight 0. | Open a PR (label model), send to Review-QA. It changes a set that goes live at 20:00 UTC, so merge it after the release. |

Pictures for all three are in `../../areas/cherry-blossom-grove-2026-11-15/blockout/`, `../../dragon-keep-2026-11-15/` and `../../new-worlds-polish-2026-11-15/`.

## Added 2026-11-15 13:26 UTC (new project thread)

- `dragon-hoard-chest-merge.bundle`: PUSHED at 13:11 UTC with a further clean merge of main 44eddd9 (head dd70b820d). Review-QA: SAME_CODE. Armed. Follow-up after it merges: the HoardChest row in `exports/gates.md` sits after the warnings list, move it into the table on the next rebuild.
- #4415 Dragon family icons: main merged in (head 75f22ce4d) after its CI was cancelled at 10:27 UTC. Review-QA: SAME_CODE. Armed.
- `new-worlds-dressing.bundle` | branch `claude/new-worlds-dressing` (new, from main 44eddd9) | no PR yet | 09e4ab73c: Snowy lake shore ring (pine clumps, rocks, snowball piles, ski pairs) and the Castle jousting field corners (barrels, crates, haystacks, banner poles, benches). Snowy 103,844 triangles, Castle 64,900. zfight 0 on both, cat spots unchanged (106 and 192 clear), toolkit QA counts same as main (18/6 and 193/5), every old part keeps its number, four new `_Swing` banner pivots on the Castle. Pictures: `../../new-worlds-polish-2026-11-15/*-dressed*.png`. | Push after 18:30 UTC, open a PR (label model), send to Review-QA, merge after the 20:00 release. It touches the same set files as nothing else held (the Water Park paint is `waterparkset.py`).
- `harvest-pumpkin-icon.bundle` | branch `claude/harvest-pumpkin-icon` (new, from main 44eddd9) | no PR yet | `CatCafe_Icon_Harvest_Pumpkin` (harvest_icons.py, one entry in icons.py, one 512 PNG), to replace the pumpkin emoji in `HarvestLogic.PUMPKIN` and HarvestStall's GLYPH (#4251, Design-Agent's harvest PRs). Checked at 150, 48 and 28 px: `../../harvest-week-2026-11-25/pumpkin-icon/pumpkin_check.png`. | Push after 18:30 UTC, PR (label model), Review-QA, then upload with upload-image.yml once on main and give the id to Design-Agent.

## 2026-11-15 13:35 UTC: Derek lifted the push hold, everything here is PUSHED
- cherry-grove-blockout: pushed to #4423 (still on hold, never arm). Motion-FX told.
- new-worlds-dressing: PR #4457. new-worlds-polish: PR #4458. harvest-pumpkin-icon: PR #4460. All label model, with Review-QA; arm on PASS.
- After #4460 merges: upload the PNG with upload-image.yml (ref main) and send the id to Design-Agent for HarvestLogic.PUMPKIN and the Stall GLYPH.
