---
name: admin-flash-2026-11-14
description: Louder admin events (#4325, PR #4332): Derek's rules for event UI (big intro, then one small strip, money only in money events), Money Storm 4x for 5 min, who owns which piece
metadata:
  type: project
  modified: 2026-11-14T23:49:09.150Z
---

Derek 2026-11-14 22:06 UTC: "I think the admin events are not flashy enough because people always leave". 22:09: "make it like 4x money for a little bit and yeah those look better" (preview OK). 22:54: "the ui is still on the screen too much in the events and the intro can over the top for event but the money amount everywhere on screen is too much". 22:55: "no need for the money showing on the events not related to money".

**Rules that follow (standing for event UI):** the intro may be big and loud; after it the screen clears to ONE small readout; no coins or money numbers all over the screen; money amounts only in money events (Money Storm); never a splash over an open window.

**Built (Motion-FX, Effects/ and Audio/ only):** `Effects/AdminFlash.luau` + `AdminFlashLogic.luau` (PR #4332): 3, 2, 1, name splash, world tint (ColorCorrectionEffect), one small strip at DisplayOrder 11 (bonus, time left, earned amount only when `KINDS` row has `money = true`), red last minute at 1 Hz, short end card. `AdminFlashLogic.KINDS` is the one table a new admin kind needs a row in (head words, stay line, look, drift). Boosted chances say LUCK ("x10 MYTHICAL LUCK"), never "x10 CATS" (Review-QA). `EventBanner.skipWhen("admin", ...)` drops the old start card while the splash shows. `AdminFlash.quietWhen(probe)` is wired by Gameplay-Engineer (`UI.isOpen() ~= nil or UI.catch.circlesActive()`) in a PR of theirs after #4332. Follow-up #4353: the Cafe Event chip no longer repeats a running admin event.

**Agreed with others:** Money Storm = 4x for its whole run, 5 min default, effect `moneyStorm` (number), server PR #4331 (Design-Agent), own cap `CafeEvents.ADMIN.moneyStormMax = 5`, replaces the event money slot. Design-Agent closed the admin bar #4217 and cut #4210 to the Admin Wheel window only; the AdminFlash strip owns the persistent readout. Nothing in Effects is tappable, so the wheel's spin prompt stays in Design-Agent's window.

**Numbers to judge by (Growth):** three logged restarts (Nov 12 14:09, Nov 12 19:10, Nov 13 02:42) recovered within about 5 min and grew during the event; the loss is the first minute after the kick. Growth logs every restart from 10 min before to 30 min after.

See [[admin-events-lane]] and [[admin-events-2026-11-14]].
