# Console pass 2 (Studio Controller Emulator), 2026-11-10 ~11:40-12:10 UTC

Build: main 8a3e53a8, `rojo build` into a new unsaved dev copy `C:\Users\Derek\Documents\cat-cafe-dev-8a3e53a8.rbxl` (nothing saved, ProfileStore says "data will not be saved"). Studio Play, owner test profile (Tier 1, tutorial on).
Plan: #2871, follows pass 1 (`console-pass-2026-11-10.md`). Tester: PC tester (local desktop session with computer use).
Screenshots: `console-pass-2-2026-11-10/` next to this file, and `recordings\pc-test-2026-11-10\` on the PC.

## How the gamepad was driven (works, unlike pass 1)
- Studio menu **Test > Controller Emulator** opens a panel with a pad picture. **Clicking a button on the picture** sends real `Gamepad1` input: `GetLastInputType()` becomes `Gamepad1`, Roblox's selection engine moves on the DPad, A clicks the selected button, CAS bindings (rings, rescue bar) receive it.
- The emulator's keyboard mapping keys (1-4, 7-0, E/R/P/O/Q/U...) did NOT reach the game from computer-use key presses.
- Gotcha: a click on the picture **holds** the button until the next mouse click anywhere, so the DPad auto-repeats (one "press" moved Store -> Cats -> Pass -> Decor -> Bag). Click an empty part of the panel after every press to release it.
- Clicking in the game viewport switches the game back to mouse mode; keep the mouse on the panel.
- Setting `GuiService.SelectedObject` from a script was cleared at once ("Setting GuiService.SelectedObject to invalid GuiObject"), so every selection below came from real DPad presses.
- Evidence: a client hook logged InputBegan/InputEnded, `SelectedObject` changes and the open windows after each press; server `[Catch]` / `[Rescue]` lines graded the ring and bar presses.

## Results
| Check | Result |
|---|---|
| Select (View) starts on the HUD Store tile; again releases | PASS |
| HUD letter caps (C, U, B, P, H) hide on gamepad | PASS (t2-00) |
| DPad moves between HUD buttons (Store, Cats, Index, Pass, Upgrades, Decor, Bag, Potions, Luck, Cash, My Cafe, Cannon, folds, Tutorial, Menu) | PASS |
| A presses the selected HUD button | PASS |
| Window auto-focus on open | PASS: Upgrades -> first row Buy; Store -> Featured tab; Cats -> barista slot 1; Index -> Rewards; Cafe Pass -> Chat tag; Decor -> Equip Best; Bag/Potions -> Use x3; Settings -> Feedback Open; Cannon -> Alleyway Launch; Day Cart (via X) -> Buy all |
| Selection comes back after close (B) | PASS: back on the tile it was opened from (also after a prompt-opened window: back on My Cafe) |
| B closes a window, even with the selection outside it | PASS |
| A buys in Upgrades (Tables bought) | PASS |
| DPad inside windows | PASS within the window, but **FAIL: it leaves the window** (issue 1) |
| Cats: reach a cat card and its detail buttons | PASS, with an extra stop on the grid's scroll frame |
| Settings slider: DPad left/right steps 10%, selection stays | PASS (100 -> 80 -> 100) |
| Intro replay (Tutorial): A next, B skip | PASS; wording "Tap as each circle closes!" on gamepad (issue 3) |
| My Cafe, Cannon -> Launch with A | PASS (flew to the Alleyway) |
| ProximityPrompt key cap shows X; X opens the station (Day Cart) | PASS (t2-12, t2-13) |
| Rescue prompt card shows X; X starts the rescue bar | PASS (t2-17) |
| Tip "A cat is stuck! Hold X by it" | PASS (gamepad wording) |
| R2 swings the net and starts the rings | PASS |
| A and R2 on catch rings | PASS: server graded circle 1 "perfect" (A), circles 2-3 "miss" (presses early, R2 and A), so both count |
| Rescue bar with A and R2 | PASS: server logged hit/miss for A and R2; UI "NICE!" / "MISS" |
| Drop / Drop bag cat key caps | PASS (text `↓` on gamepad; seen in the HUD tree, not on screen) |
| Tackle bar key cap | **FAIL: shows Q on gamepad** (issue 2) |
| Catch ring hint | **FAIL: "Press Space or click as each circle meets its ring" on gamepad** (issue 3) |
| "Thanks for playing" gift popup | **FAIL: no focus, B does nothing** (issue 4); reachable by DPad up from the bottom row |
| Rescue "Give up" | **FAIL: unreachable** (Select ignored during a rescue, B does nothing) (issue 4) |
| Every window without a keyboard | PASS for every HUD window and station tried. Quests and Bait tiles are hidden at Tier 1 (not tested). First-catch hold ring not tested (profile already has catches) |

## Issues filed (label qa)
1. Gamepad: the selection leaves an open window onto HUD buttons behind it.
2. Gamepad: the Tackle bar key cap shows Q.
3. Gamepad: the catch ring hint (and intro line) say Space/click/tap.
4. Gamepad: the gift popup and the rescue "Give up" can't be used.
(Numbers in the doc report.)

## UX notes (not filed)
- Auto-focus picks a bulk or paid button in three windows: Bag "Use x3" (uses all), Day Cart "Buy all", Cafe Pass "Chat tag" (Robux). A single tap of A does the biggest action.
- Store focuses the tab rail, not a product (fine, but differs from the "skip the tabs" rule in #2887).
- Up from Upgrades row 2 goes to the window X instead of row 1 when row 1 is scrolled half out of view.
- During the pass the "How is it so far?" ask slid in over the bottom row; DPad up from the travel row went into it and my A answered "no" (Studio session only, no save).
