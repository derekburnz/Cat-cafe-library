---
name: design-agent-held-pushes-2026-11-15
description: Design-Agent local commits held for the Nov 15 18:30 UTC CI freeze, with branches, bases and what each closes
metadata:
  type: project
---
Coordinator rule (Nov 15 10:45 UTC): no new PRs or game repo pushes until 18:30 UTC unless for Sunday's 20:00 update. Design-Agent committed these locally in its scratchpad worktrees, to push after 18:30 (a send_later fires 18:31):
- claude/money-card (wt-mc, bc30b598b), stacked on GE's #4444 claude/money-card-source: #4437 2x Money boost card (Screens/MoneyCard, Components/MoneyCardLogic, moneyCard LiveFlag default on). Pictures Design-Agent/money-card-2026-11-15/.
- claude/starter-moment (wt-sm, bf8ac820b) off main: #4438 part 2, Starter Bundle card 45 s after a rank up to Tier 2+ or 2 min into a later-day session; first-day timer removed (shared/StarterSuggest.due).
- claude/booth-week-tab (wt-bw, 794ab77d2, plus decor From the Ticket Booth/Harvest Stall labels), stacked on #4429 claude/booth-ticket-picture: #4061 This week tab for ticketBooth.week (GE's server half also pushes after 18:30) and the Booth Plush picture. Picture Design-Agent/booth-week-2026-11-15/.
- claude/pad-luck-card (wt-plc, ecefdbd77) off main: #4224 gap 4, the Luck card takes pad focus, Press B to close, B closes (GamepadNav.card). Gate scene GamepadLuckCard.
- #4107 Fusion Observatory window: Review-QA PASS at 5a805f79b (11:10 UTC). Arm it together with GE's #4136 after 20:00 UTC, not before.
- Booth stack: after GE pushes claude/booth-plush-prize and claude/booth-weekly-shelf (after 18:30), move claude/booth-week-tab onto claude/booth-weekly-shelf (local, unpushed, so a rebase is fine) and send one stack to Review-QA.
If the scratchpad is gone, rebuild from these notes. Related: [[design-agent-late-station-pictures]].
