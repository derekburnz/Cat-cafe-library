# #4097 new-player walk, dev copy on origin/main 382690732, phone 667x375

Setup: Studio Play is owner test mode, so passes count as owned and money climbs fast. The Studio mock store keeps the save between plays and Stop doesn't release it, so a reset can't be carried into a new Play. A reset inside a running server never fires "first customer served", because the server's tip counter keeps the old lifetime coins. So this covers two runs:
- Run A (try1/, after an in-session reset to step 0): join to first check-in.
- Run B (main folder, save loaded at step 4): "Catch a 2nd cat" to the second check-in.

## Run A (step 0 to first check-in), UTC
- 01:14:48 Step 0. Pill "Hop in the cannon to fly to the Alleyway!", a yellow trail and a "Cannon xx m away" marker. Goal panel: Cozy Cafe. (02-step0)
- 01:14:55 Cannon menu, only Alleyway open. Launch. (03-cannon)
- 01:15:09 Card "To the Alleyway!". Controls anchored for the flight.
- 01:15:12 Landed. TACKLE bar and "Safe 12:43" show before the player has caught anything. The "Alley 3 m away" marker sits over the character. Pill "Follow the trail and catch the cat! Click by it". (05-landed)
- 01:15:44 Catch circles with "Wait for the circle to reach its ring". The HUD hides.
- 01:15:46 PURRFECT. Carry card "Carrying Smoke / Bring it to the camp!" sits in the middle over the character. "Bring it here" marker. (06-catch)
- 01:16:08 Check-in: card "NEW COMMON CAT!", toast "Smoke is on its way to your cafe!". You're sent home. The tutorial goes step 2, 3, 4 within one second. (07)
- 01:16:13 Hint "Buy the Bait bowl in Upgrades (U)" plus the green Buy pill and an arrow at Upgrades. No customer served yet (see setup). (08, 09)

## Run B (step 4 to second check-in), UTC
- 01:22:25 Join. Humanoid ws=20, not anchored, at client time 1.0 s: you can move at once. Goal "Catch a 2nd cat 0/2", but the hint says "Buy the Bait bowl in Upgrades (U)" and there's an arrow at Upgrades. No trail, no marker, no stray pointer. Two stacked pills cover the character. (01-join-step4)
- 01:23:10 Tapped the green Buy pill: the bowl is bought straight from the pill. Hint "Put Kibble in your bowl on the back step (F)". Bowl button with an arrow. The "Bowl 1 m away" marker covers the head. Screen dimmed. (02)
- 01:23:3x F opens the Bait Bowl menu with an arrow at Use. (03)
- 01:23:37 "A cat is on its way to your bowl", "A cat is coming! 1s". (04)
- 01:23:37 to 01:23:40 First-bait cutscene, "Click to skip".
- 01:23:41 Card "A CAT CAME TO BOWL 1!", "YOUR FIRST RARE!", Tame it. (05)
- 01:24:01 Tamed. Card "NEW RARE CAT!" (gone after 2 s). Hint "Hop in the cannon to catch more cats!". Cannon marker. Goal reads "Catch a 2nd cat 1/2" although the player now owns 2 cats.
- 01:24:03 The character walked to the cannon at speed 24 without my input, and the cannon menu was open. (06)
- 01:24:07 "Hide tips with x" for 6 s.
- 01:24:17 Rich customer pill "Walk closer" by the cafe.
- 01:24:38 Launch. Hint "A cat is stuck in the Alleyway! Hop in the cannon". (07)
- 01:24:41 Landed. Hint "A cat is stuck near the camp! Free it". "Stuck cat" marker, trail, edge arrow.
- 01:24:43 Ask card "A rich customer is at your cafe! Go to my cafe / Later" pops up 2 s after landing, over the middle of the screen, pulling the player home in the middle of the tutorial. (08) It stays until answered (Later at about 01:25:04). (09)
- The paw "stuck cat" marker at the top right sits on the goal panel and the "Free spin at the Town Square" line. (09)
- 01:25:24 Rescue prompt (E) for Bandit Cat. The hint pill is replaced by the prompt. (10)
- 01:25:35 Rescue bar "Hit the green!". The HUD and goal hide. (11)
- 01:25:52 Rescued. Carry card in the middle. Goal "Bring your cat to the camp". The carry marker sits over the Store and Pass buttons on phone. (12)
- 01:26:06 Second check-in: card "NEW EPIC CAT!". The goal jumps straight to "Cozy Cafe 3/5". "Catch a 2nd cat" never shows done. (13, 14)
