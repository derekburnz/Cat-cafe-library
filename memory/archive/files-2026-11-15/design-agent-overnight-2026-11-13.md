---
name: design-agent-overnight-2026-11-13
description: Design-Agent's overnight queue 2026-11-13 (local branches waiting to become PRs, new switch returnGift, what was closed)
metadata:
  type: project
  modified: 2026-11-13T02:14:26.887Z
---

Design-Agent overnight 2026-11-13 (one PR at a time on claude/project-thread-gmf5up; the rest wait as local branches with patches in /mnt/project-files/Design-Agent/patches/).

- Merged: #3767, #3783 (Secret roam), #3786 (#3694 s3), #3795 (intro Skip), #3806 (#3772 returnGift, 05:12 UTC).
- #3824 merged 06:04 UTC: first bowl cat card, one wide glowing "Tame it!", no X or Let go while tutorialStep is 4. Card loss was only ~2% of first_bait (the v6 gap is the first rescue). Tell Growth-Agent when live for the v7 after read on #3815.
- returnGift switch ON since 06:05 UTC Nov 13 (build live 05:50). First gifts pay from Nov 14 UTC.
- #3830 Mouse Dash doc merged 06:20 UTC.
- Derek 11:22 UTC: Mystic Pool Collect cut off on mobile -> #3848, PR #3850 (short screens: card 20 px shorter), auto-merge on. Picture Design-Agent/for-derek-2026-11-13/mystic-pool-phone-before-after.png.
- New switch `returnGift` (#3772, off): golden crate once per account on the first later-day join, for accounts with telemetry.firstDay >= Config.ReturnGiftFromDay 20770 (2026-11-13). Marked in codesRedeemed key "giftreturn", no save version step (Gameplay-Engineer's advice: an optional mark in codesRedeemed beats a version bump, since a bumped PR stays unarmed until a restart is OK'd). First-session recap moved from 15 to 8 minutes (RecapFirstSessionSeconds 480).
- #3773 changes the intro_on half of the #3666 introSplit test from its live time: tell Growth-Agent the time so the halves are read before and after.
- #3776 (store touch Buy) closed as no change: price is on the Buy button, spacing fine on smallphone.
- Achievement claim toasts do not show on main by design: ToastRules.quiet drops green toasts not on KEEP (#3080). Add a KEEP pattern when a new gift toast must show.
- Force push to the thread branch is blocked by the classifier; after a merge, the reset branch is a fast-forward of the merged head, so a plain push works.

**Why:** a new thread or session must know the queue order and the switch.
**How to apply:** push the next local branch only after the open PR merges; see [[design-agent-launch-night-2026-11-12]].
