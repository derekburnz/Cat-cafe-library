---
name: cat-cafe-ui-rules
description: Derek's standing Cat Cafe UI rules from his 2026-10-27 live playtest (no button ears, only X closes, hide locked areas, calm menus, separate Cats and Index)
metadata:
  type: feedback
  modified: 2026-10-28T01:40:13.012Z
---

From Derek's live playtest notes 2026-10-27 22:26 to 22:42 (built in PR #358):
- No cat ears on buttons ("just adds too much clutter"); window headers keep theirs.
- Only a window's X closes it, never a tap inside or beside it.
- Higher tier areas never show as buttons until unlocked (Derek 2026-10-28 00:49). World place bubbles: only My Cafe keeps one; no bubbles over areas, gates, the dealer cart or the Town Square, players use the in-game signs and signpost (Derek 2026-10-28 01:39, #432, replaces the near-the-gate rule).
- Menus calm and easy to read: soft latte body, high contrast small text.
- The Cats (equip) screen and the Index are separate windows, never tabs of one.
- Everywhere a cat is shown (Index card, Cats screen, hover card, catch result) its favourite role is bold with the role icon beside it (Derek 2026-10-27 22:40, repeated 2026-10-28 01:06 because only the Cats screen had it).
- Symbols should look high quality: drawn icon set #377 shipped; Derek 01:05 wants them a little sharper, the Index to show only the next reward bigger with an Expand milestones toggle, and no boost pill overlapping prize icons.
- Tackle has no big button (Derek 2026-10-27 23:25): a small bar that slowly recharges after a tackle shows when it is ready. No aim arrow on the ground either (Derek 2026-10-28 01:14, removed in #414).
- No "Safe zone" or "Catching area, tackles on" status bubble under the tier bar (Derek 2026-10-28 00:51): clutter.
- No area rates popup on entering an area, or anywhere (Derek 01:00).
- The Codes popup sits centred on screen (Derek 00:54).
- HUD counters, clock and status are outlined text with no box; only things you press look like buttons; no top centre tier pill (Derek 00:52, mockup okayed 12:01, built #538). New HUD status lines follow the same style.
- Potions are expected in game: the potion button and server (F64) are queued right after the area set placement (Derek 00:51).
- Every menu stays brief, simple and easy on the eyes; extra detail goes behind a click on the item or a Details button (Derek 2026-10-28 01:09). Odds lines show rarity names and percents in rarity colours on one short row, gold and charm breakdown behind Details (01:08).
- Bait food prices go up a little (Derek 01:09; Design-Agent sets the numbers in data-model).

- Code rule (2026-11-02, #738): UI/init.luau sat at 196 of Luau's 200 locals per function. New module-level code goes inside a `do ... end` block (create its UI.x table just before the block so uses type check) or in its own module; the catch, rescue and prompt code and the tips code are already in blocks.

**Why:** Derek found the busy, bright v11 menus hard to read and use.
**How to apply:** any new screen or button follows these; see [[cat-cafe-ui-state]].
