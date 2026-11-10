# Studio checks: backpack, cannon landing, station build-in, townsfolk (2026-11-09)

From the Animation-Engineer thread, for Laptop-Tester. Test on current `main` in the dev place, with no console errors on either side.

**Seeing a second player's view.** In Studio, go to Test, then Clients and Servers. Set Players to 2 and press Start. One server window and two client windows open (Player1 and Player2). Do each action in Player1's window, then look at Player1 from Player2's window. To read attributes, open the Explorer and Properties panes in the Server window, or in a client window to see what that client sees. Attributes are at the bottom of Properties.

## 1. Backpack (#2719, #2733; PR #2722)
Setup: a save that owns the Backpack. Buy it at Juniper's Mystery Market cart, item id `backpack`, or give it with the owner test tools. Repeat the checks on an R15 avatar and an R6 avatar (Game Settings, Avatar, Avatar Type).

1. **Wearing it.**
   - `Workspace.<Player1>` has a Model named `WornBackpack`, behind the torso: `UpperTorso` on R15, `Torso` on R6.
   - Its body part holds a Weld named `PackWeld` (Part0 = the torso).
   - The flap has a Weld named `FlapHinge` with CFrame attributes `Shut` and `Open`.
   - The cat face on the pack looks backward, away from the player.
   - Player2 sees the pack on Player1.
   - Respawn (reset): the pack comes back.
   - Buying the Backpack mid-session puts it on at once.
2. **Empty.** The flap is shut (`FlapHinge.C0` equals its `Shut` attribute) and the bag is its normal size.
3. **First catch.**
   - The cat goes in the pack. Player1's character gets the attribute `PackedCatId` = the cat's id, and a Model named `PackedCat` sits in the character.
   - Only the cat's head shows over the top, facing backward (the same way as the pack's face). The rest of the cat is hidden.
   - The flap stands open, at 90 degrees, without hitting the head.
   - The bag is about 12% wider and 10% deeper than when empty. Its back stays against the player.
   - Player2 sees the same.
4. **Second catch.** The second cat goes in the arms (a Model named `HeldCat`), and the packed cat stays in the pack.
5. **Drop and tackle.**
   - Drop twice: the first drop takes the cat in the arms, the second takes the packed cat. Once the pack is empty, `PackedCatId` clears, the flap shuts and the bag shrinks back.
   - With only the pack filled, you can still tackle (#2731).
   - Getting tackled, or dying, takes the cat out the same way.
6. **Cannon flight with a packed cat.** The pack and the head ride along with the body for the whole flight and the landing. Nothing is left behind or floating.

## 2. Cannon landing (#2690 PR #2698; #2779 PR #2780)
1. **Lock time.**
   - Fire any cannon. During the flight the character has `Launching` = true and a `CannonLaunchAt` number.
   - About 3.5 s after launch your feet touch, and you can walk again about 0.25 s later. The server lets go at 3.75 s (Config `CannonLaunchSeconds` = 3.75), when the attributes clear.
   - The camera is yours again at the same moment: mouse or arrow keys turn it.
   - The kneel, the dust and the landing sound still line up with the touch.
2. **Camera stays out of the cannon.**
   - Cannon to the Alleyway camp, then to the Park, Neighbourhood, Woods and Sewer camps (and the Desert and Ruins when you can).
   - On each landing the camera ends up outside the camp's cannon with you in view, never on a solid red and yellow screen.
   - When control comes back, the view doesn't jump.
   - Fly back to the Town Square once too.

## 3. Station build-in (#2687; PR #2756)
Setup: a save at Tier 3 or higher that hasn't seen an area's reveal. The seen flag is the `tipsSeen` key `reveal_<area>`, for example `reveal_park`. Use a fresh save, or clear that key with the owner test tools.

1. Walk or fly into the Park. The station (Picnic Basket, a model tagged `CampExtra` with `Area` = `park`) builds itself:
   - Every piece drops in from a few studs above, turning, and lands with a snap, bottom to top, over about 2.3 s.
   - At the end every piece is back exactly in place, nothing is see-through, and nothing collides while it drops.
   - It plays once: walk out and back in, and it doesn't play again.
2. Reduce Motion on (Roblox settings): the station only fades in, over 0.6 s.
3. Afterwards the Lost and Found lid (Sewer) and the Fish Pond rod (Woods) still rattle and cast normally.

## 4. Camp growth and townsfolk cats (#2687; PRs #2802 and #2800, once merged)
1. **The camps.**
   - With a Tier 3 save, a client folder `Workspace.CampGrowth` holds `CatCafe_Camp_Park_Growth` and `CatCafe_Camp_Neighbourhood_Growth`.
   - Each stands beside its station with a stall, lanterns and props.
   - Each has three townsfolk cats (`CatCafe_NPC_Townsfolk_*`), all different, sitting facing the camp.
   - The Woods and Sewer camps grow only once you reach Tier 4 or 5, and they grow as soon as you rank up.
   - Player2 at a lower tier doesn't see Player1's growth.
2. **The cats.**
   - Idle: each cat looks around a little, nods, twitches an ear now and then and sways its tail. No two move in step. The hat moves with the head.
   - Walk within about 14 studs: the cat turns its head to you and waves the front paw on your side three times. It keeps watching you while you stay (up to 60 degrees), and greets again only after 25 s.
   - You can walk through the cats, but not through the camp props.
3. **First reveal.** The growth builds in with the station.
4. **Reduce Motion.** The cats stay still.

Report anything off with a screenshot, the client or server window it came from, and the console line if there is one.
