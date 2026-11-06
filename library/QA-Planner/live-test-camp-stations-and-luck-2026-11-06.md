# Live test: camp stations, Lost and Found and Luck (build 0a526de4, 2026-11-06)

For Derek2, on the live build. The cloud checks already pass (CampExtras 49, Pity/Luck/DayLight, Pace 20). These are the parts only a player can see. Say "fine" or what is off for each number. Takes about 20 minutes. Needs Tier 5 (owner test mode #1774 can set it).

## A. Camp stations (#1133, #1154, #1232, #1536, #1732)
1. **Seen from afar.** Land from the cannon at each camp: Park (Picnic), Neighbourhood (Yard Sale), Woods (Fish Pond), Sewer (Lost and Found). Each station is easy to see. The Picnic Basket also shows from the cafe district.
2. **The "!"** shows over a station only while something waits for you, and goes away when you claim it.
3. **Picnic:** a warm glow under the parasol while a potion waits (off while refilling). Thermos steams.
4. **Yard Sale:** take the free crate. Try again straight away: it says when the next one comes (every 4 h). The sign swings (blocked by #1800, skip if not fixed yet).
5. **Fish Pond:** collect. It holds up to 36 fish and fills 1 every 10 minutes.
6. **Golden Pond pass (use owner test mode):** collect the pond from the cannon picker from anywhere, with the Collect button on the Woods card. Without the pass, from outside the camp it is refused.
7. **Lost and Found:** the "Lost & Found" booth with a bell and sign. When finds wait (up to 3), the bell wobbles and a sign bulb blinks. Press collect: all finds open in one prize toast. With Reduce Motion on (Roblox menu, Esc, Settings), the wobble stays still.

## B. Luck (#1572)
8. **Pity sign** on the Town Square shows the countdown (it was blank on an earlier build).
9. **Lucky/Golden/Rainbow Day:** when one is on, the sky tints gold and the Luck popup shows the odds.
10. **Pity cat:** when it spawns, one banner names the area, the cat stays until night, and the first catcher gets it. A second player confirms nobody else gets it too.
11. **Lucky Cat statue:** upgrade it with coins and Luck goes up.

## Where results go
Reply on the checklist issue (the one this file is linked from). QA-Planner logs each pass or fail, files a ticket per failure, and closes items.
