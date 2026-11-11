# Lighter HUD: research note

Derek, 2026-10-28 00:52: "these ui boxes need some fixing they clutter up the screen too much. Look at popular roblox games and get some ideas I don't think a lot of those even need backgrounds". His screenshots showed the money and golden fish pills, the top tier pill, the clock chip and the Next goal card.

Mockup: `hud-before-after.png` in this folder (top: now, bottom: lighter).

## What popular Roblox games do

These notes come from how these games' HUDs are known to look, not from a fresh play session.

- **Steal a Brainrot:** cash is big green outlined text with the per-second rate beside it, with no box behind it.
- **Grow a Garden:** Sheckles are green outlined text. Weather and events show as outlined text too, and the only shapes on screen are the buttons.
- **Blox Fruits:** Beli and Fragments are coloured outlined numbers in a corner, with no box.
- **Pet Simulator 99:** each currency is an icon plus a chunky outlined number. Quests are a light side list that can fold away.
- **Adopt Me** is the exception: it keeps a box around the Bucks counter.

The common rule is that counters, timers and status are an icon plus outlined text with no box. Only things you press look like buttons. Progress is a slim bar with its numbers above it.

## Proposed change (one PR after Derek's yes)

1. **Money and golden fish:** no box. A slightly bigger coin and number with the dark outline, and the green "+$2.6/s" beside the money. Tapping a counter still shows the exact amount.
2. **Clock:** no chip. The sun or moon plus "Day 3:29" as outlined text, which turns orange at dusk as now. The night tips line becomes outlined text too.
3. **Tier and next goal merged:** the top-centre tier pill goes, so the middle of the screen is clear. Its name sits small above the goal on the right ("Tier 1 · Corner Cafe"), then "Next: Cozy Cafe" and one slim bar per requirement with its numbers. A tap still opens the rank up card. The "Rank up!" sticker and the gold ready look move onto this block. At the top tier only the tier name shows.
4. **Unchanged:** the left menu pills, the bottom travel row and the top-right icon tiles, because they are buttons. The potion timers are already boxless.
