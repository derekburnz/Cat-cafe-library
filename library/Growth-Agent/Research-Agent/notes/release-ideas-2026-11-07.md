# Release ideas, round 2 (Research-Agent, 2026-11-07)

Focus: what a new Roblox game should have at release beyond the first-hour set (#1893, #1895, #1896, #1897). Directional sources, not hard numbers.

## What exists already (not repeated)
What's New board and Saturday update cadence, codes, group bonus board (docs/growth/launch-ops.md); monetization guardrails (docs/growth/monetization.md); funnels and error telemetry (#1888, BugReportService, ClientErrors); like prompts; lighter phone setting.

## Gaps found
- No Roblox badges anywhere in the code (no BadgeService). Badges show on the game page.
- No written release gate: soft launch (Experience Beta), pass criteria, device matrix.
- Nothing checks that no pass or Store prompt reaches a player before about 30 minutes of play.
- No content calendar for the first 4 weeks; the update board has no queue behind it, and no seasonal (winter) event is planned.

## Ranked picks
1. Roblox badges: about 20 free badges (5 per day free; extras 100 Robux each), mapped to existing achievements and first-hour milestones. Badges show on the game page and give a chase. Server BadgeService; creating them in Creator Hub is Derek's.
2. Release gate and soft launch: private/beta stage first; go wide only when D1 is about 30%+ and tutorial completion about 80%+ (outside guide's rule of thumb); device matrix (low-end phone, tablet, console, desktop); memory and load checks. Derek decides the release date.
3. Store-offer timing guard: no pass prompt or Store pop-up before about 30 minutes of play; free players can enjoy about 90% of the game; cosmetics before consumables.
4. First-4-weeks content calendar: weekly Saturday updates queued ahead (Rescue Rally weekend, Lucky/Rainbow days, codes) plus a winter seasonal event. Needs Derek's release date.

## Sources
- https://rowatcher.com/news/the-complete-roblox-game-launch-checklist-for-2026
- https://create.roblox.com/docs/production/publishing/badges
- https://rowatcher.com/news/roblox-s-algorithm-gives-new-games-two-boosts-then-nothing
