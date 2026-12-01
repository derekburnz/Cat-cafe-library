---
name: review-qa-agent-notes
description: Review-QA-Agent working notes (verdict flow, what the thread cannot do, test tooling, where the full state lives), as of 2026-11-12 00:35 UTC
metadata:
  type: project
  modified: 2026-11-12T00:57:02.273Z
---

REBUILD 2026-11-22 15:15 UTC (new project): role file "State 2026-11-21" section wins. Board was empty (0 open PRs, 0 open issues on Cat-Cafe). Old thread ids are dead; message the coordinator or use list_threads. Arm with the GitHub MCP enable_pr_auto_merge (MERGE) after a PASS (drafts refuse; owner marks ready). Derek 2026-11-22 20:11 UTC: go with our recommended pick without asking him. Cloudcheck misses CI luau-lsp 1.70.1 strict errors; owners run the real one. Roblox records only 100 custom event names (CustomEvent has ~254, Nov 22): a NEW Telemetry.custom name is likely never recorded; ask PRs to reuse a recorded name (as #5668 leaveLogFold).

TOP RULE (Derek 2026-11-14 11:42 UTC): "DONT STOP IF STUCK park it and continue on others". Between Studio checks keep reviewing every open PR and take open issues in any lane; park anything stuck with the coordinator in one line; never end a turn while open PRs or issues remain.

Full current state (passed PRs with heads, Mouse Dash open items, CI failure study) is in the library role file `library/Review-QA-Agent/Review QA Agent.md`, section "Current state, 2026-11-12 00:30 UTC" (library PR #13, merged to main 2026-11-12 00:31 UTC).

- Derek, 2026-11-12 00:44 UTC: "leave it out". The local code checker (luau-lsp, rojo, selene, StyLua in the cloud environment) is dropped: no restart for it, no `./check.sh` run, rely on the GitHub checks. The role file's "first thing after a restart" line is out of date on this point.
- UPDATE 2026-11-17: in the new project the reviewer thread CAN mark ready and arm (ccr ready_for_review then ccr auto_merge merge, worked on #5075). Old note: The reviewer thread cannot arm or merge PRs (refused as "Merge Without Review"), in the game repo or the library repo. Owners arm their own PRs after a PASS on the exact head. Running downloaded tools or installers is also refused.
- Thread ids 2026-11-17 (new project): Motion-FX cmsg_01WMctLtVBdq3PtmMq1eAcCuCCwrgdRZLdkf8A2osrkKNN, Gameplay-Engineer cmsg_01WMctLtVBdq3PtmMq1eAcCu3UTFzLJoCyG2pmzxn79P5v, Model-Agent cmsg_01WMctLtVBdq3PtmMq1eAcCuGPoVzSA1bp5tAbeSdji6Wq, Sync cmsg_01WMctLtVBdq3PtmMq1eAcCuBH5rWNW3vnkYUJvYoNYa5P. Send each verdict to the PR author's thread; never send a placeholder to another thread.
- Verdicts: owners ask with `message_thread` and get PASS, CHANGES NEEDED or SAME_CODE directly; the coordinator gets one line. Every verdict says whether a restart is needed (Derek 2026-11-11 21:10 UTC: no restarts for now).
- Review routine additions: run `node uigate.mjs --scene <Name>` for every UI file a PR touches, with main merged in. Count Telemetry.custom fields: only three are sent (FIELD_KEYS), a fourth is dropped silently (#3413 and mouse_dash_run from #3403 had four).
- cloudcheck: full `run-tests.mjs` takes about 15 minutes and 2 GB; never more than one at a time. Use `--filter <Spec>`. One `npm ci` in the main clone, symlink `node_modules` into each worktree. `get_job_logs` with `failed_only` and small `tail_lines` reads CI failures.
- Open at 00:35 UTC: #3413 (Mouse Dash telemetry) is CHANGES NEEDED, waiting on a new head from Gameplay-Engineer. Mouse Dash (#3296) still owes step 4b, AssetCheck for images 106053188764774 and 116753136904678, and a Studio run before `mouseDash` goes on and `circleStreak` goes off.
- Launch: update goes live Thursday 2026-11-12 22:00 UTC (5 PM Toronto) with one restart at the push, a 1 hour boost event, global 2x money and a 100 golden fish gift at +3 minutes (Derek, 00:50 UTC). Tracking issue #3424. Pre-push checklist: `/mnt/project-files/Review-QA-Agent/launch-checks-2026-11-12.md`. Launch PRs go first in the review queue.

**Why:** a fresh thread would otherwise retry arming, parallel test runs and tool installs.
**How to apply:** read with [[cat-cafe-current-state]] and the role file.

Roblox UI facts proved in Studio, 2026-11-14 (#4158, #4161, #4156):
- Active = true on a Frame or TextLabel does NOT stop GuiButtons under it firing. A popover must be a TextButton (AutoButtonColor false, Text "") or hold a full-size blank sink button.
- GuiObject.AbsolutePosition is measured below the top inset even in an IgnoreGuiInset gui. Anything placed from WorldToViewportPoint needs HUD boxes = AbsolutePosition + GuiService:GetGuiInset() (58 px in Studio).
- The PC Studio session cannot fake touch (Scale.isTouch stays false), so phone-only code paths are checked by code or by Derek with Studio's device emulator. The console's Luau Heap can't list threads by script:line.

- Laptop Studio MCP clicks (2026-11-14): the MCP mouse uses screenshot coordinates, 1.25x the 1350x632 viewport. Click at the viewport point x 1.25 or catches and buttons miss. Studio window can't be brought to front (no desktop control): captures time out or render black; Play camera can't be turned. Local rojo copies have no DataStore, so arcade rounds (Mouse Dash "Waking up") can't start.

- Cloud container (2026-11-15): the full `uigate.mjs --devices --tablets` run on main never finishes inside the 2 h background limit (killed twice; two at once ran out of memory). Do not run it here; rely on CI's device gate and run `--profile X --scene A,B` for the scenes a PR touches. Kill orphans with `pkill -f uigate.mjs`.
- Laptop RC pictures stay on the laptop (qa-2026-11-14) until a library sync; the laptop cannot push, so give owners the laptop paths.
- Nov 17: SignalBehavior: scripts cannot read Workspace.SignalBehavior; Sync's BindableEvent test shows the QA place runs Immediate (handlers fire synchronously). Live place setting unchecked; code that connects right after changing a property should still be written to survive Deferred (connect in task.defer).
- Nov 18 (#5175 miss): a diff body can use a name like `Shared` that is not a local in that file (UI/init has ReplicatedStorage at top, no Shared). Grep the file for `^local <name>` for every bare global a new function uses; CI analyze catches it, local diffs do not.
- Nov 18 (#5191 miss): a new PlayerState field needs three hops: server buildState, UIController applyState (explicit field copy list), then the screen. Check applyState whenever a PR adds a state field.

- 2026-11-18 trap (#5211 reverted by #5231): moving a trail or arrow target onto a walk-up circle makes players step into it, and the ring opens its window by itself. Check what every new target opens on touch, and where it sits in the tutorial scene, before passing.

- Gate from 2026-11-18 13:33 UTC (coordinator, after the #5211 revert): fail any PR that changes the tutorial or first-session flow unless the change sits behind an off switch (LiveFlags, off by default or flippable live).
