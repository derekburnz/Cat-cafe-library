# Gameplay-Engineer handoff (paused 2026-11-11 12:25 UTC for the GitHub suspension)

Nothing pushed since GitHub started returning 403. All work below is committed locally only.

1. Analytics rate limit (fix for "You have sent too many events"): branch friend/telemetry-rate, worktree /home/user/wt-tele, commit b4c8c4df. Done: EventGate module + spec (6 pass), Telemetry send() routed through it, strict check and gate pass, decisions entry added. Next: push, open PR, get Review-Agent's pass.
2. #3276 decor auto-lock off: branch friend/decor-lock-off, worktree /home/user/wt-lock, WIP commit. Specs (Trade, ProfileSchema, SaveDrill, TradeLogic, Stress) and strict check pass. Left: fix the gate's boolean? type error in Trade.setPieceLocked (lines 171-172), add the decisions.md entry, run the full suite, push, PR.
3. PR #3275 (one-tap Buy on the tutorial strip): pushed at 3523f3ab, waits for Review-Agent. Do not arm before a pass.
4. PR #3253 (shorter nights): waits for #3261 to merge, then merge main and publish 500 with no restart.
5. After that: #3272 end-of-session thumbs card.
6. New from Derek (12:27 UTC): the tutorial dimming works, but a thin bright line runs across the middle of the screen (screenshot in this thread's history). It's probably a seam between the dim overlay frames from scale rounding. Likely files: src/client/UI/Components/TutorialArrow.luau, StepTarget.luau, TutorialGlow.luau. When work resumes, open an issue (ui) first, then fix it, e.g. by overlapping the frames by 1 px or snapping them to whole pixels.
7. New from Derek (12:28 UTC): the cat cutscene is good, but the dimming and the food bowl arrow should turn off as soon as the player puts food in the bowl. Right now they stay on through the 5-second wait before the cat arrives, which reads as "still waiting for you". When work resumes, open an issue (ui) first, then hide the dim and arrow once the bowl holds food (state.bait set).
