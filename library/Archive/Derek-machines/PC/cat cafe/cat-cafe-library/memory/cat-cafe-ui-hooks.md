---
name: cat-cafe-ui-hooks
description: Names other threads agreed with the UI for upcoming F101 rally, F102 trading, F103 crate reel and F84 camp screens (VFX tags, sound cues, server hooks), as of 2026-11-02
metadata:
  type: project
  modified: 2026-11-01T23:38:28.514Z
---

Agreed with VFX-Agent (2026-11-01 23:37) for features the UI has not built yet:
- F101 Rescue Rally banner: the bar track Frame is named "RallyBar" (anywhere in PlayerGui). VFX reads RallyState and RallyPoint itself and draws "+N" and paws in its own ScreenGui "EffectsRally" at DisplayOrder 11.
- F102 trading: on TradeDone the UI tags each "You get" picture with CollectionService tag "TradeGot", then hides the originals one frame later (VFX clones them at DisplayOrder 21 and flies them to CatCafeHUD.Root.Menu.Cats). "Trade done!" text can stay.
- F103 crate reel: timing numbers live in shared Config as CrateReel* (spec crate-reel.md); tell VFX-Agent the names when the PR is up so its lid rattle lines up.
  VFX-Agent 2026-11-02 (#653): add `CrateReelLanded = Signal.new() :: Signal.Signal<()>` to Moments, fired once at the reel's stop and on a skip tap, never with Reduce Motion; Market.luau opens the crate on it (fallback: computed stop + 1.5 s). VFX times the stop from CrateReelLandingTile, CrateReelTopSpeed, CrateReelRampSeconds, CrateReelStopSeconds as ramp + (landing - 1 - top*ramp/2 - 4)/top + stop = 2.8833 s, linear ramp then ease-out cubic over the last top*stop/3 tiles (4 with today's numbers); tell VFX if the reel measures differently.

Sound-Agent cues (PR #634, silent until the ids PR), all through playSound:
- F103: "uiReelTick" each tile line crossing the marker (the cue rate-limits to 0.06 s), "uiReelStop" at the stop, then "jingleEpic", "jingleLegendary" or "jingleMythical" by rarity (none for Common and Rare). A skip tap goes straight to the stop sound.
- F102: "uiTradeTick" once per countdown second 5 to 1, "uiTradeDone" on TradeDone ("uiTrade" stays the Cat Collector's).
- F101: "rallyCheer" when the banner reaches each step.

F94 part 2 built in the UI (contract has it). F93: VFX bursts off CatCafeCatchCircles.Root.ResultWord (Visible only while shown), rule = Effects/Logic.catchWord.

**Why:** these were agreed by message while the UI work is still queued; a later thread would otherwise pick other names and break the effects.
**How to apply:** use these names when building the screens; see [[cat-cafe-ui-queue]] for order.

Gameplay-Engineer F84 (PR #643, 2026-11-02 00:06): the server sets a "Camp" attribute on each character (10 Hz) with the area id of the camp it stands in, nil outside; Wayfinding.isSafe and the zone chip can read it (fits Derek's "no safe area banner" note). The intro calls UI.cannon.flight("alley", boomAt - 0.9, 0.4) in shot 1 and setShot with section 2 shot numbers (3, 4 and 7 skipped when the Alleyway camp has not streamed in).

F87 and F96 hooks moved to [[cat-cafe-ui-hooks-f87-f96]].
