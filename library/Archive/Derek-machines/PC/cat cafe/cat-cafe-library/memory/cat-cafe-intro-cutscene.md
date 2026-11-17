---
name: cat-cafe-intro-cutscene
description: Intro tutorial cutscene F72 (Tutorial-Agent thread): current 10-shot shape, Skip bar, roofs-on rule, where the spec and storyboard live, who builds it
metadata:
  type: project
  modified: 2026-10-28T01:35:19.954Z
---

Derek 2026-10-27 20:11 asked for a quick camera fly-through before a new player plays, important things first, small Skip bottom right, dismissable Tutorial button at the top. Approved 20:45: new players land just inside their own back door; every save starts with introSeen false; the four area cuts stay 0.45 s each. First cut (9 shots) is built on main (IntroController, shared/Intro, Screens/Intro, IntroService).

Derek 2026-10-28 00:57 (decided, no approval round): Skip waits 5 s with a bar filling on the pill (full at once on a replay); show you catching the cat, holding it and running it home, then quickly giving it a job. Spec PR #409 (merged): 10 shots, 25.5 s. 1 crane over your roof into the alley, 2 catch demo (PERFECT 1.3, cat hops into your arms; Skip pressable at 5.0 s), 3 run home through the yard gate (plot-local camera), 4 the job (job card, Tuxedo seated at waiter_1 in BowTie and Vest), 5 rank up to the Park gate, 6 four area cuts, 7 Index Board, 8 Town Square wheel and Codes Cat, 9 night and sunrise, 10 back to you. You are a local copy of your avatar; the demo cat is a Tuxedo. IntroDone shot 0 to 10 plus version 2.

Roofs (Derek 01:22 "roof is see through while inside no need for it"; 00:53 the roofless cafe in the intro looked wrong): no intro shot fades a roof; shot 4 is filmed from inside, plot-local camera (-2, 7, -12.5) to (-2, 6.5, -10) looking at (-6, 2, 6), up the middle aisle past waiter_1 to the back door (PR #423, then #436 for #433's two table columns at x ±10; keep x between -2 and -1, off x 0 where customers walk in). #415 dropped the walk-in roof fade.

Build: UI half (Skip bar, UI.intro.jobCard by the waiter spot) merged as #448; engineer half (shared/Intro SHOTS 10 and SKIP_AFTER 5, shots, staging, IntroService) merged as Gameplay-Engineer's #471 (04:58). Playtest boxes in #471 still open. Run home ends about 1.0 s into shot 3 on west row plots (plot 1), 1.4 s on the east row; intro_cutscene shot field reads "version:shot" (#472). Animation-Engineer's crossed-arms carry pose is used once it lands.

Repo spec: docs/design/cat-cafe/intro-cutscene.md (one shot table for the F84 hometown; the town v3.1 cut is in git history). Thread folder /mnt/project-files/Tutorial-Agent/: intro-cutscene-spec.md (copy of the repo spec), intro-cutscene-storyboard.html (top-down pacing preview, F84 camps drawn close, your cafe on plot 1), f72-doc-texts.md (stale). No artifacts (Derek 21:53).

Replays keep Skip ready at once, no bar wait (Derek's blanket OK 2026-10-28 12:02 to the recommendation).

F84 reshoot (spec PR #576, auto-merge, 2026-10-28 14:30): version 3, 24.3 s, ten shots, starts and ends at the hometown spawn (0, -14) facing the cannon; back door landing spot goes. 1 cafe front to cannon (copy climbs in), 2 BOOM, clouds "To the Alleyway!", landing on the Alleyway camp pad, 3 catch at S = g + 10u + 5r (g the east lane's way out), 4 carry into the camp, check-in hop into the basket, 5 job in the cafe (old shot 4 camera), 6 four other camps 0.45 s each, 7 Alleyway camp board, 8 square, 9 night, 10 swoop to spawn, then the first-flight hint. Hooks: VFX-Agent Cannon.playStaged and checkInStaged; UI-Engineer UI.cannon.flight("alley", shotStart - 0.9, 0.4) (#575). Asked Design-Agent to reword the tutorial stray rule (data-model line 378) and gdd beat 2.

**Why:** a later thread picking this up needs the current shape, the roof rule and who owns which part.
**How to apply:** build from intro-cutscene.md; on a town change, get new numbers from Design-Agent and have Tutorial-Agent recheck them and redraw the storyboard. Thread cmsg_013qN89qm42ki2LesckytTSMQdwgX2bWHpNx8xAY4tUtaD; related [[cat-cafe-ui-state]], [[cat-cafe-town-layout-v3]], [[cat-cafe-v08-night]].
