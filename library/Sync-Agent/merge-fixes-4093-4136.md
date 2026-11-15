# Merge-main fixes for #4093 and #4136 (Sync-Agent, 10:30 UTC Nov 15)

Trial merge of origin/main into each branch. Not pushed (only the owner pushes to its branch).

## #4136 claude/fusion-server (Gameplay-Engineer): 3 files, all keep-both
- `src/shared/LiveFlags.luau` OFF_BY_DEFAULT table: keep `fusion = true,` AND main's `deviceFixes = true,` `afkButton = true,`.
- `tests/specs/Config.spec.luau` (about line 661): keep the four Fusion keys (`FusionCopies`, `FusionGoldSeconds`,
  `FusionRainbowSeconds`, `FusionTier`) AND main's `AutoBowlPassId = true, -- #4266 ...`.
- `tests/specs/LiveFlags.spec.luau`:
  - the "starts off with ..." string: take main's and add fusion at the end:
    `... tier8, tier9, tier10, autoBowl, mailbox and fusion alone beside it`
  - the `or key ==` chain: main's `or key == "deviceFixes"` and `or key == "mailbox" -- #4249` plus
    `or key == "fusion" -- #4104`
  - the count: **53** (main's 52 plus fusion).

## #4093 claude/fish-store-switch (Design-Agent): 5 files, two need thought
- `src/shared/Remotes.luau`: keep main's block (BuyTicketPrize, GiveToKeep, PickDragonCard, KeepCards, SlotDragonCard,
  SetDragonColour); this branch adds nothing there, and its own remote stays where it is.
- `src/client/UI/init.luau`:
  - rows (about line 9655): main's autoBowl `flags`/`config` block, ending in
    `return StoreLogic.rows(config, PassShop.owned(), state.longNap, view())`. Check that the branch's `owned()` is
    the same as `PassShop.owned()`; if it adds fish-bought passes, use it in main's call instead.
  - both render spots (about 9688 and 9806): keep `screen:setFish((state :: any).fishStore, state.goldenFish or 0)`
    and take main's `screen:setDeal((state :: any).dailyDeal, state.tier) -- #3996, #4238`.
- `tests/specs/LiveFlags.spec.luau`: take main's string and chain; this branch's count 38 is from an old base, so take
  main's **52** unless the branch adds a new OFF_BY_DEFAULT key (then 53 and add it to the string and chain).
- `tools/cloudcheck/uigate-scenes.luau` (about 12632): two different scenes collided. Keep BOTH as separate entries:
  the branch's whole `StoreFish` scene and main's whole `StorePacksTab` scene. The conflict cuts each scene's head
  and body apart, so rebuild each from its own branch file.
- `src/client/UI/Screens/Store.luau`, 3 hunks:
  1. about 1145, the buy press: keep the branch's `self:_tap(entry.row, entry.passId)`, and make sure `_tap` passes
     main's `entry.source` on to `buy` (main added the buy source tag, #4176).
  2. about 1322, the button paint (the real one): main moved the button code inline (StoreLogic.button, hides the
     button when `row.owned`), and above it (about line 993) main already sets `local was = StoreLogic.saleWas(...)`
     and `line`. Keep the branch's `local owned = self:_paintButton(entry, row)`, `entry.owned.Visible = owned` and
     the fish-mode `entry.dim` line (check that `_paintButton` also hides the button when `row.owned`, as main's code
     does). Then, instead of the branch's second `local was`, use `if self._fishMode then was = nil end`, and for the
     badge use: `if was then StoreLogic.saleBadge(was) elseif self._fishMode then nil elseif line ~= nil then line
     else StoreLogic.badge(row, self._prices, self._ownedIds)`.
  3. about 1370, the deal card reset: keep both, `entry.dealRobux = false` and main's `entry.row = nil` plus
     `entry.info.Visible = false`.
