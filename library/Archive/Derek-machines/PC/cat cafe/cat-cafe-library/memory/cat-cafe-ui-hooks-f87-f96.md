---
name: cat-cafe-ui-hooks-f87-f96
description: Server and controller hooks the UI uses for F87 easy start and F96 Bellhop Cat, with build status as of 2026-11-02 08:30 UTC
metadata:
  type: project
  modified: 2026-11-02T08:08:59.124Z
---

F87 easy start (Gameplay-Engineer #687, #705, #735), all three UI parts live (#738 v116, #740 v118, #745 v119):
- Tutorial stray model attribute Beginner = user id; a Miss on it says "Try again!" (N301).
- S->C ShowTip(id) -> UI.tips.show; events tipSeen(id, skipped?) (also "feedback_ask", "stuck_help"), clearTips(), sendFeedback(face, chip?).
- PlayerState tipsSeen, feedbackAsked, stuckHelpShown; UIController.refreshTutorial calls UI.tutorial.hint(s).
- UI events introChoice(from) and stuckNudge(kind) wait for UIController to forward them as TelemetryReport("intro_choice"/"stuck_nudge"); asked of Gameplay-Engineer.

F96 Bellhop Cat (server #734, asks #739); UI is #751 (2026-11-02, in review):
- StarterCatController calls UI.starterCat.open(view), close(), update(view) every 0.2 s, result(ok, reason?); view { claimed, gate "task" | "group", line?, rate }. Events claimStarterCat(), joinGroup().
- bellhop_cat has area "exclusive" and exclusive = true: Index Exclusive page (Cats tab only, not counted), "Can't sell" in the cat room, no Keeps up tag.
- UIController.showAsk calls UI.asks.show(id) -> boolean for favorite_ask (tip card, no tipSeen from the UI); like_ask goes through UI.tips.show; notify_ask is Roblox's prompt.
- Claim card = showCatFound with extra banner, line, rate.

F95 welcome back card: client cannot tell Long Nap ownership; asked Gameplay-Engineer 2026-11-02 for ProfileSync longNap: boolean?. Card reads state.longNap (nil = free line).

F88 hooks: [[cat-cafe-ui-hooks-f88]]. Queue: [[cat-cafe-ui-queue]].

**Why:** agreed by message; a later thread would otherwise pick other names.
**How to apply:** use these names; check main before rebuilding anything listed as live.
