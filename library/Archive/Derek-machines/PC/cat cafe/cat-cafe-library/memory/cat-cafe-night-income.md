---
name: cat-cafe-night-income
description: Cat Cafe night income, night owls and rich customer tip (F31, PR #123) contract: settle epoch, sync rate, RichTipService, anchor, remote, debug hook
metadata:
  type: project
  modified: 2026-10-27T07:58:28.489Z
---

F31 (PR #123, merged 2026-10-27 as d5ea6c7; design v0.5 F44 later closes the cafe at night and removes the night owls). Night income: cafes earn Config.NightIncomeMultiplier 0.6 of the day rate at night. Economy.settle(profile, now, clockEpoch) splits the window at dusk and dawn with Clock.nightSecondsBetween; every server settle passes ClockService.epoch() (os.time of clock 0). Economy.incomePerSecond stays the DAY rate (offline pay and rateAtLogout use it). ProfileSync incomePerSecond is the CURRENT rate; every player is synced at dusk and dawn. Plot attribute Rate stays the day rate (UI CafeSigns multiply at night); the server sign line shows the current rate.

Night owls: client CustomerController spawns every CustomerSpawnSecondsNight 12 at night; seated customers no longer leave at dusk.

Rich tip: server/Services/RichTipService. Rolls RichChance 0.15 every RichCheckSeconds 60 by day for each earning cafe WITH tables level >= 1 (deviation from data-model section 12, flagged to the reviewer; the rich customer sits at table 1). Record by plot index, mirrored to plot attributes RichTipAmount and RichTipExpiresAt (os.time). ClaimRichTip() remote, 1/s, owner only, before expiry, within RichTipRangeStuds 12 + 2 of the plot's RichTipAnchor (Layout.plot.richTip on table 1). Expiry checked every second and paid to the owner; leave pays in a DataService.beforeRelease finalizer; PlotService.release clears the attributes. Client: UIController binds UI.richTip to the own plot and fires Moments RichArrive and RichTipClaim; CustomerController sends CatCafe_NPC_Customer_Rich to table 1 and builds a local gold coin pile on the anchor. Studio: CatCafeDebug:Invoke("richTip", nil, 20).

Clean-up PR #124 (merged 2026-10-27, e8f5daa) retired EquipLure, equippedLure, Layout.lureSpots, Catalog.lureSpotsPerArea and Config.RescueHoldSeconds.

**Why:** UI, audio, QA and reviewer threads build and test against these names.
**How to apply:** check the live code first if #123 or #124 merged or changed; see [[cat-cafe-bait-dealer]], [[cat-cafe-ui-state]], [[cat-cafe-pr-stack]].
