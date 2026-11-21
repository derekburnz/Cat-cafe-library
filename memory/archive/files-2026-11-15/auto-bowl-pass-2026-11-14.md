---
name: auto-bowl-pass-2026-11-14
description: Auto Bowl game pass (#4266) OK'd by Derek at R$19 on Nov 14: switches, free New cat pop-ups switch, client/server contract, branches
metadata:
  type: project
  modified: 2026-11-14T19:12:10.208Z
---
Derek 2026-11-14 18:52 UTC asked for a cheap game pass with auto claim and auto refill for the Bait Bowl, sold in the Store and in the empty space of the Bowl window over Refill. 19:00 UTC: "looks good" (R$19, name Auto Bowl, regional pricing) plus a free switch for everyone to turn off the new-cat pop-ups from the bowl. Issue #4266; Bowl tile "!" for an empty bowl with food (#4267) ships with it.

Mock: Design-Agent/auto-bowl-2026-11-14/auto-bowl-mock.png. Auto claim = Tame as the tap does; auto refill = best owned food, never buys.

Contract (agreed with GE 19:11 UTC): no new remote. shared/Settings booleans (GE adds them, default true) via SetSetting: autoBowlClaim, autoBowlRefill (owners only), bowlNewCatCard (everyone). state.autoBowl = { owned }. CatCaught 4th arg source "bowl"; UIController passes extra.source; client toasts instead of the Cat found card when bowlNewCatCard is false.

Branches: client claude/auto-bowl-ui (Design-Agent: LiveFlags `autoBowl` OFF_BY_DEFAULT, Config.AutoBowlPassId, passes.json entry and icon from Growth); server claude/auto-bowl (GE). Growth creates the pass off sale with the game-passes workflow on the client branch and sends the id.

Pass id 2088615375 (Growth, 19:32 UTC, off sale). Client PR #4302 (claude/auto-bowl-ui, Config + passes.json id in, behind autoBowl switch; Store card also waits for the switch); server PR #4281. Wording: "Claims cats, uses your best food".

**Why:** Derek thinks it can be a good seller.
**How to apply:** pass goes on sale only after the server side is live. Related: [[mailbox-2026-11-14]].
