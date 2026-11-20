---
name: design-specs-2026-11-14
description: Design-Agent specs written overnight Nov 14 (Today's Deal #3996, friend joiners #3995) and who builds what
metadata:
  type: project
  modified: 2026-11-14T12:35:00.000Z
---

Specs written by Design-Agent on 2026-11-14 under Derek's overnight OK; all live in the Library under Design-Agent/notes/.

- **Today's Deal #3996** (todays-deal-3996.md): four fixed R$25 deals rotating by UTC day, Tier 2+, `dailyDeal` switch off, once per UTC day. Token deal falls back to deal 1 if restricted, traitBundles off or bank full. No countdown, a "Tomorrow:" line. GE builds products deal_1..4 and `PlayerState.dailyDeal`; Design-Agent builds the Featured card after.
- **Friend joiners #3995** (friend-join-3995.md): landing at the pal's door already exists (F92). New, behind `palJoin` switch: nearest free plot to the pal, no auto intro on that join (out of intro test), "You joined Sam!" and "Mia joined you!" notes with NO bonus wording (Derek 2026-11-13 19:25 UTC), first strip line "Your cafe is next to Sam's", `pal_join` event. GE server side; Design-Agent notes and strip.

- Builds (04:45 UTC): Today's Deal card #4146 (Studio PASS, retarget to main and arm once GE's #4137 merges); friend-join notes and strip line #4153 stacked on GE's #4141; UI gate crowd check #4148 (armed), its real overlaps listed on #3990.

- 05:40 UTC: #3961 and #3965 are all built except Relic Museum #4138 (waits on Studio); close both when it merges. The Garden Nursery (LawnStall) is retired since #1760 (no stall placed, Yard Sale sells lawn pieces): never rebuild it. #3990 overlap audit done: fixes #4156, #4158 (edge arrow: reach, then square, else hidden), #4160 (spin line), #4161 (popovers Active); the rest listed as by design on the issue.

- 06:25 UTC: Relic Museum #4138 merged; #3961 and #3965 closed.

- 08:52 UTC: UI gate CatchHudBack fix #4165 merged; #4148, #4154, #4156 to #4161 all merged. Still waiting: #4146 on GE's #4137, #4153 on GE's #4141 (retarget to main, arm).

- 09:25 UTC: CatPortrait goldTone #4167 merged (switch off; Studio look with goldTone on still owed by Review-QA before the switch goes on).

- 09:58 UTC: Today's Deal card #4146 and friend-join notes #4153 merged (both switches off; deal products still need Derek to create them).

- The Grand Opening strip (#1893) never reaches real clients (UI.update doesn't copy grandOpening); kept off on purpose until the onboarding v7 read, see #4162.

**Why:** a later thread picking up the build needs the picks without re-asking.
**How to apply:** build from the note files; Derek can still change any pick.

Related: [[design-agent-lane]]

- 12:35 UTC: Money button #4173 armed (green, offers 2x then 3x then 4x with live prices, hidden once 4x owned, Derek 12:09 UTC). #4093 Robux/Fish switch has GE's #4086 (5038a0a99) and main merged, Review-QA PASS, held until Sunday 18:30 UTC with #4086. goldTone stays off until Model-Agent fixes the Tabby/Brownie muzzle colour. Starter Bundle card #4180 (GE): asked GE for one-line title "Get the Starter Bundle", "R$99", a gate scene ending with the card up; AskCard one-button look is #4186. Gate tip: a Store scene run alone can fail on layout warm-up (StoreDeal value line); run it after "Store".
