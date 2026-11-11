# Console pass (gamepad emulation), 2026-11-10 ~01:30 UTC

Build: main 6b4cb4fe (includes #2887 menus, #2883 sliders/feed/key caps, #2879 DPad drop), unsaved dev copy, Studio Play, owner test profile (Tier 4).
Plan: #2871. Tester: Desktop-Tester (Studio MCP).

## How "gamepad" was emulated, and its limit
Studio MCP user_keyboard_input can send gamepad KeyCodes (ButtonA/B/X/Y, ButtonR2, ButtonSelect, DPad*), but the InputObject arrives with UserInputType = Keyboard. So:
- handlers that check only KeyCode (UserInputService.InputBegan) are tested for real;
- anything gated on GamepadNav.isGamepad() (UserInputService:GetLastInputType() is a Gamepad) is NOT exercised: window auto-focus on open, selection restore on close, gamepad key caps;
- Roblox's own selection engine ignores these keys: DPad does not move GuiService.SelectedObject, and A does not click the selected button;
- ContextActionService bindings do not receive tool input at all (Space also failed): catch rings and rescue bar presses can't be tested this way.
A real check needs Studio's Controller Emulator (Test tab, a click) or a physical controller.

## Results
| Check | Result |
|---|---|
| B closes the open window (Upgrades, Decor, Cats, Potions, Quests, Bait, Settings) | PASS |
| Select (View) with no window: selects the HUD Store tile; pressed again clears | PASS |
| Select inside a window lands on its first useful button (Upgrades: tables Buy; Decor: Equip Best; Potions: Use All; Bait: action) | PASS |
| R2 swings the net and starts a catch on a stray in reach | PASS (NetSwung hit, CatchSchedule) |
| A / R2 on catch rings | NOT TESTABLE (CAS binding; Space fails the same way) |
| Rescue bar with A | NOT TESTABLE (same) |
| DPad down drops the carried cat | PASS (HeldCat gone) |
| Y tackles (hands empty) | PASS (TackleAt set). Y while carrying does nothing, as the server refuses a carrier's tackle |
| Settings slider: selected, DPad left x3 then right x1 | PASS (Music 100% -> 70% -> 80%, selection stays on the slider) |
| Cat Room feed tile selected, A held 2.5 s | PASS (snack count x5 -> x1, repeats) |
| Cat Room feed tile, A tap | NOT TESTABLE (the tap feeds via the button's own click, which only a real gamepad A fires) |
| Window auto-focus on open, selection back on close | NOT TESTABLE (needs isGamepad). Code read: Modal.open defers GamepadNav.focus, Modal.close restores; looks right |
| Gamepad key caps (X on catch card, down-arrow on Drop, letter caps hidden) | NOT TESTABLE (needs isGamepad). In keyboard mode the letter caps show as expected (screenshot) |
| ProximityPrompt X (catch, pick-up, stations) | NOT TESTABLE |

No confirmed gaps, so no qa issues filed. Every NOT TESTABLE row needs the Controller Emulator or a real controller (#2871 item 7).

## Second pass attempt (01:35 UTC): blocked
Goal: put the game in gamepad mode (GetLastInputType = Gamepad1) to test auto-focus, restore, key caps, DPad navigation, A clicks, rings, rescue and prompt X.
- computer-use request_access for Roblox Studio (to toggle Test > Device > Controller emulator): user_denied (auto, Remote Control session).
- VirtualInputManager:HandleGamepadConnect / HandleGamepadButtonInput: "lacking capability RobloxScript".
- Studio MCP user_keyboard_input: gamepad KeyCodes arrive as UserInputType.Keyboard.
Nothing tested, changed or saved. Needs Derek: a real controller plugged into the PC (fastest), or screen control allowed for a local session, or the emulator clicked by hand. The 10-item checklist was sent to Derek in the project thread.
