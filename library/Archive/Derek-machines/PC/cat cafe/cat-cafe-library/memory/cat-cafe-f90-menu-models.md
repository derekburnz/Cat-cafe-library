---
name: cat-cafe-f90-menu-models
description: Model-Agent's F90 cats-make-orders model contract (menu items, plates, tray, coin bag, oven, Carry attachment), agreed 2026-11-02 09:22 UTC
metadata:
  type: project
  modified: 2026-11-02T09:23:06.459Z
---

F90 (cats-make-orders.md) models, Model-Agent started 09:22 UTC 2026-11-02; Gameplay-Engineer's proposed names are the contract. PR numbers to follow.

- CatCafe_Menu_<Id> for Coffee, Milk, CakeSlice, PawCookie, Tea, FishBiscuit, KittyCupcake, HotCocoa, PancakeStack, Sundae, StrawberryRoll, RainbowCake: food on its plate, pivot at the plate's base centre, front -Z, no collision. Plate is child Model `<name>_Plate`, 1.1 across, top at 0.12; food stays inside the circle and under 1.1 tall, so it sits on the round table top (2.6 up) beside a tip pile.
- CatCafe_Menu_GoldPlate: same size and pivot as `_Plate`. Rich customer: hide `_Plate`, pivot GoldPlate to the item's pivot.
- CatCafe_Menu_Tray: pivot at underside centre, 1.4 across, Attachment `Item` at top centre (0.15 up); an item's pivot goes on `Item`.
- CatCafe_Menu_CoinBag: pivot at base centre, about 0.7 tall; rides the head like the tray.
- CatCafe_Cafe_Oven: pivot at base centre, front -Z, about 3 wide, 2.4 deep, 3.4 tall; Attachment `DoorGlow` at the door window centre on the front face; `_Pane` lights at night like other panes. Layout.cafe needs its anchor behind the counter.
- Head carry: Model-Agent adds Attachment `Carry` at the head top centre in the Head of every cat model (walking and sitting) in a separate cat PR. Tray and bag pivots go on `Carry`; until then use Head.CFrame * (0, head half height, 0).
- Walking with a tray goes through Animation's CafeWalk.go(cat, route, {tray = model}) ([[cat-cafe-cafe-walk]]).

**Why:** F90 is next in the Gameplay-Engineer queue ([[cat-cafe-gameplay-engineer-queue]]) once these land; the relay would otherwise be lost.
**How to apply:** build CustomerController's orders against these names; tell Model-Agent if anything changes.
