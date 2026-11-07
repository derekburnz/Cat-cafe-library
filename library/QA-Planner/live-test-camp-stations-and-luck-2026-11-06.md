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

## C. Day rolls and pity cat, in detail (#1572 sections 1g and 1h)
12. **Day rolls:** across a few game days, Lucky (about 1 in 3), Golden (1 in 5) and Rainbow (1 in 10) days turn up, and they can stack. Each shows its sky tint and its line on the Luck popup.
13. **Pity timer:** the Town Square sign counts down a global clock, about 30 minutes to a legendary and 2 hours to a mythic. When it ends one pity cat appears for the whole game in one random area (higher areas preferred), with one banner and sound naming the area.
14. **Two servers or two players:** the countdown shows the same time for both; the first to catch the cat gets it and the other sees "caught"; the cat leaves at night.

## D. Carry and catching (#1139, #1480; #1480 is closed into #1139 and #1139 into the live checklist)
15. **Catch a cat and carry it home:** the cat shows on your folded arms (not empty arms), the right way up, and only one cat shows. Put it down: the cat appears again, no leftover copy.
16. **Carry a few different cats** (one per rarity, one with an outfit): each shows its body, head, ears and tail. Walk, jump, and get tackled while carrying.
17. **A second player** watches you carry: they see the same cat in your arms.
18. **On a phone:** a carried cat doesn't cover the screen.
If the arms are empty, press F9 and send the `[Carry #1480]` lines. After this passes, Animation-Engineer removes the temporary `[Carry #1480]` F9 debug lines from `Effects/Carry.luau`.

## E. Fresh account (#945)
19. **Fresh-account run:** do the intro, make the intro choice, leave before Tier 2, then go idle once. (Two accounts already ran fine; a third is the extra.) Nothing needs reporting unless something looks off.

## F. Store v2 and the free Jukebox (#1823, #1875)
20. **Store > Featured:** the hero card shows the Starter Bundle (or the King Cat bundle if already bought), greyed "✓ Yours" cards for what you own, and pink New dots on the tabs and the HUD Store tile (seen fine in Studio, 2026-11-07). The "Worth R$X" line and the Best Value badge belong to the King Cat Pack only, so check them with a non-owner account on live: Passes tab > King Cat Pack shows "Worth R$X" and exactly one Best Value badge. (Owner test mode marks King Pack owned, so it shows "✓ Yours" there. The Starter Bundle gets no Worth line or badge on purpose: Monetization-Agent, 2026-11-07, its parts are never priced alone.)
21. **Free Jukebox:** the four cafe songs show in Decor > Style for everyone (no pass needed), and there is no Jukebox card in the store.

## Where results go
Reply on the checklist issue (the one this file is linked from). QA-Planner logs each pass or fail, files a ticket per failure, and closes items.

## Update 2026-11-07 (Derek2)
Two-player and group items are dropped and no longer block closing #1880: pity cat first catcher (item 10 second-player part), same countdown on two servers (item 14), a second player seeing a carry (item 17). Carry is fine (Derek2). What is left: the solo items, plus the Picnic "!" and the gold sky tint once UI-Engineer's fix is live.
