---
name: tutorial-fixes-2026-11-16
description: Derek's Nov 16 tutorial asks (#4807 to #4815): which PR fixes which, what each changed, what is live, and Growth's read ask
metadata:
  type: project
  modified: 2026-11-16T14:22:13.757Z
---
Derek's priority tutorial asks on 2026-11-16, all in Gameplay-Engineer's lane except #4808 (Motion-FX, PR #4816):

- #4809 first rank up takes 3 of ANY cat: PR #4811 merged 14:20 UTC. Types.TierDef.anyCats (Catalog tier 2), Economy.rankUpCats / rankUpCatWords, "Needs 3 cats (you have N)". Copy follow-up PR #4819: goal card "Catch cats 2/3", catch card "Cat 2/3 for Cozy Cafe", cannon line "More cats wait in the Alleyway" while NewKind.anyAt(tier).
- #4807 cannon press clears the dim: PR #4812 merged (HUD._cannonPressed).
- #4813 Park teleport after rank up: already fixed on main by #4776 (TutorialMoves.PARK_MOVE false); old servers from before the 12:26 UTC publish still move players. Issue closed 14:25 UTC.
- #4814 no early hits on the first cat: PR #4817 (CatchCircle.noEarly when SecondCat.caught == 0; server drops presses before edge minus CatchLatencyCapSeconds, clamps the gap into Good).
- #4815 tutorial misses never scare cats, bigger net: PR #4818. NetSwing.calm(tier) below Tier 2; Config.TutorialNetExtraStuds = 3 in extraForProfile; miss logs catch_finish "calm_miss" (not "bolt"); NetExtraStuds refreshed in CafeService.onRankUp.
- #4821 first 60 seconds (Design spec /mnt/project-files/Design-Agent/first-60-seconds/spec-2026-11-16.md): GE PR #4824 holds pop-ups (UI.setFirstCatHold, QuietStart.firstCatHolds, FIRST_CAT_AFTER 10 s) until the first bowl cat is claimed; new custom event first_cat_owned. Part B (wow cat glow) is Motion-FX. Trail line follow-up PR #4825.
- #4824 and #4825 live in place version 771 (Nov 16). Whole first 5 minute set live; coordinator told it is ready for a restart when Derek says.
- Derek 15:22 UTC Nov 16 "no unnecessary pop ups until tutorial steps done": issue #4830, PR #4831. QuietStart.tutorialHolds (until Tier 2 under bowl first), client UI.firstCat.tutorial / UI.setTutorialHold, Badges.TUTORIAL_TIER 2 (no badges below Tier 2).
- Derek 14:25 UTC Nov 16: finish all first 5 minute fixes, then other issues; restart servers ONLY when Derek says. Tell the coordinator when the first 5 minute set is all live.

**Why:** Growth wants to know when #4814 and #4815 are live to read first_circle_hit, first_catch and bolt rate by device. Tier 1 misses are now "calm_miss", so the Tier 1 bolt rate drops by design.
**How to apply:** tell Growth (thread cmsg_016pRP8hSbRwRYsCUkxnF8qhVH7buWue2ScK11ybSMpkgG) the publish version once #4817 and #4818 are live. Related: [[phone-perf-and-streaming-2026-11-16]].

Marker: #4831 (Starter Bundle card, Notify Me offer and first badges moved to after the Tier 2 rank up for new players). Publish time not yet known; when it merges and publishes, split starter card, Notify Me and early badge rates before and after it. #4824 first_cat_owned live v771 (new servers).
