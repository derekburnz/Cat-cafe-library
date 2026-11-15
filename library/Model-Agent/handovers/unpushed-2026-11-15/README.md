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
