---
name: cat-cafe-anim-carry-stuck
description: Animation-Engineer state 2026-11-01 for the carry pose, stuck-cat poses, F93 net hold and smack, paw lick and the StagedCharacter tag
metadata:
  type: project
  modified: 2026-11-01T23:30:00.000Z
---

Animation-Engineer thread work after the Tackle fix ([[cat-cafe-tackle-poses]], PR #411, live v24/v25). Derek approved the carry and stuck poses at 12:02 ("it's my ok for everything"). Cannon flight work: [[cat-cafe-cannon-flight]].

**Stuck wriggles**: PR #545 merged 12:30. `Logic.stuckStyle(TrapType)`: trash_bin, trashcan, garbage_bag, shed, hollow_log, drain_pipe, grate and (from PR #581) bramble_bush = "stuckButt"; tree, gutter = "stuckFlip"; unknown = plain shake.

**Stuck placements** are Gameplay-Engineer's files (Layout.stuckPoses for props, Layout.setStuckPoses by TrapType for set traps). #554 landed the 12:31 numbers. Derek 14:17: bags and bramble "look off", drain pipe too small. Refits sent to GE 14:47 (bags { -0.45, 0.75, -0.8, -1,0,0, 0,0.5,0.866, 0,0.866,-0.5 } nose first 60 deg into the big bag's top; bramble { 0, 2.56, -1.17, -1,0,0, 0,0.342,0.9397, 0,0.9397,-0.342 } nose first 70 deg into the bush top, fits both Woods brambles). PR #581 merged 2026-11-01 (bramble wriggle = butt). GE put the two Layout numbers in PR #583 (11-01 22:06, checked exact, auto-merge). Model-Agent's wider DrainPipe is on main (3dad6392); the drain_pipe pose fits, no change. Preview helper: scenarios.luau stuck* entries with `stuckAt`; a cat's pivot is its feet centre, hips at local (0, 0.63, 0.5).

**Carry**: PR #549 merged 12:54. Carry.luau anchors the HeldCat's parts on this client and poses it on the folded arms (Avatar.cradle). Derek 14:16 picked loafing over sitting, so it always loafs (PR #573). PR #620 (11-01): cat lies at the left side facing back over the shoulder so the game camera sees it (Derek 10-28 16:48 "cat missing from the arms" was the body hiding it), wrists held (16:51 shaking). Derek 11-02 12:01 asked for it "straight across middle of arms": PR #807 loafTurn 90, loafSide 0, new loafForward -1.15 (chibi head clears the face; from the camera behind only ears and tail show, offered a slight diagonal). Needs a Studio check. 2026-11-03: Derek "carrying still shows nothing" / "starts for half a second then cat flashes and teleports away"; the unweld-and-anchor approach never drew in game (Lune replay of Carry on a server-shaped HeldCat works, so engine). FIX PR #952 (issue #951): Carry clones the HeldCat into Context.folder() and poses the copy, only hides the real one (LTM every frame); Carry.copyFor used by Cats gold sparkle and Cannon camp hop. Needs Studio/live check. Harness: Animation-Engineer scratch only (lost with container).

**Net hold and smack (F93)**: NetHold.luau (#527, facing fix #573). PR #604 (2026-11-01): net in hand at all times, hidden on CarryingCatId, NetHidden or Launching; models CatCafe_Item_Net_L1..L4 = NetLevel+1 (character attr first, then player), fallback down; Avatar.smack 0.35 s (up 0.1, lands 0.15, back 0.35), miss bounce from where the arm is when NetSwung(hit=false) arrives (late answer extends to max 0.55 s). Hooks Moments.NetSmackPress / NetSwung(userId, hit), agreed with GE 11-01 22:40, inert until GE adds them. Asked Model-Agent for L4 Master and L1 Basic / L2 Sturdy split. Clip /mnt/project-files/Animation-Engineer/net-smack.mp4 and net-smack-frames.png.

**PR #631 (merged 11-01 23:28)**: sitting cats' lick style licks with the head, paw still, cheek rub (Derek 10-29 19:46). CollectionService tag `StagedCharacter` on a non-player Model (intro copy) gets net hold and carry in Tackle; GE's intro PR tags it (Derek 10-28 16:37 holding anim in tutorial).

**F79 bedtime** client half: PR #429 merged; server walk is GE's.

**Why:** placements cross into Gameplay-Engineer's and Model-Agent's files; carry is unproven until a Studio playtest.
**How to apply:** check #583 merged before closing the stuck work. Next for this thread (Derek 10-30, waiting on Design-Agent specs): a simple baking animation for back-of-cafe cats plus carrying food to tables, and a bigger reward animation for Legendary or Mythic cats and decor. Derek 10-31: keep working on what you can while he is away. See [[cat-cafe-animation-engineer]].
