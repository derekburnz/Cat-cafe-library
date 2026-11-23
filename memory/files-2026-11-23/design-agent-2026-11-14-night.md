---
name: design-agent-2026-11-14-night
description: Design-Agent PRs from 21:13 UTC Nov 14: catch nudge, loading screen, Cats menu, Decor index scroll, live secret odds, AFK tile
metadata:
  type: project
  modified: 2026-11-15T01:32:00Z
---
Asks from Derek on 2026-11-14 night, all under the standing auto-merge OK once Review-QA passes them:

- **#4316 touch catch nudge**, **#4318** idea bubble removed (closes #4257; parked mailbox branch still references FeedbackCallout, drop it when merging), **#4321 cute loading screen** (WHAT'S NEW card list is Components/LoadingNews.ENTRIES, edit each update), **#4322** "Smooth mode" (key stays lowPerformance).
- **#4342** Cats menu (#4256): AUTO its own button beside Equip Best, gaps between tabs.
- **#4345** crate pressed short of fish flashes grey (#4274). Review-QA QoL idea, not asked: grey before the tap too (#1818 chose no greyed button).
- **#4349** Decor Index is one scroll of sections like the Cats index (#4265); cells build lazily as sections near view.
- **#4351** Mystic Pool odds redraw when `secretTrait` flips live (it flips at 01:00 UTC Nov 15 with Rift Run). Before it, players already in kept the old odds until rejoin. Must be live before the flip (GE hand-publishes).
- **#4352** AFK tile (#4346 client; server GE #4347 behind `afkButton`). Stacked on Mailbox #4334. UI.afk is bound by UI.update (UI.bindAfk); Feedback moves into the Menu list while the Mailbox or AFK tile shows (HUD._feedbackInMenu).
- Admin event UI (Derek 22:54/22:55 UTC, too much on screen, money only on money events): Motion-FX's AdminFlash splash plus one strip owns the readout (#4332, chip quiet follow-up claude/admin-chip-quiet, wheel KINDS row on effect key `wheel`). **#4210** cut to the Admin Wheel window only (AdminEventBar deleted, opens itself once per event 4 s after the wheel comes up), retargeted to main, with Review-QA. #4217 closed. #4352 armed 23:51 UTC.

**Why:** Derek's asks this evening; #4351 is an odds-disclosure fix (monetization-policy 2.1).
- After midnight (Nov 15): **#4351 merged** ~01:00 UTC (GE publishes). **#4349** armed after it. **#4354** milestones ◀ ▶ (shared Components/SidePager, Cafe Pass uses it too), Studio PASS, armed; **#4357** stacked follow-up: row ends on a whole card. **#4355** Pick a cat faces kept between opens (Components/FaceShelf), merged. **#4356** Store Packs tab turns through pack icons with a light sweep, icon 72% of button height. #4210 Spun edge fix in; the "5 ... Crate" plural is GE's Payout.pay line. Model-Agent renders Today's Deal pictures (#4246, ids to ShopIcons Icon_Deal_Fish/Tokens/Crates/Haul, card in Store._fillDeal).

- 01:00 to 01:30 UTC Nov 15: luau-lsp 1.70.1 in CI rejects `for _, x in maybeList or {} do` (cast `(list or {}) :: { T }`) and Selene rejects one-argument assert; fixed on #4321, #4327, #4331, #4334, #4349, #4352. Local luau-lsp and rojo binaries: scratchpad tools/ (lsp.sh). **#4318** map theme bubble removal: Derek 01:19 UTC "remove it asap", no switch exists, main merged in and armed; tell him when the publish carrying it is green. **#4246** deal pictures in (ShopIcons.deal), Review-QA PASS, armed; after merge run Dev products set (fromFile=deal_1..4) so prompts show new names. **#4368** What's new NEXT row from Config.UpdateEvents (Growth ask), with Review-QA.
**How to apply:** arm #4349 only after #4351 merges (keeps #4351's CI from re-running). Related: [[auto-bowl-pass-2026-11-14]], [[mailbox-2026-11-14]].
