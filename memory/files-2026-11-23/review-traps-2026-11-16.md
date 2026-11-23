---
name: review-traps-2026-11-16
description: Review-QA traps found overnight Nov 16: PlayerState fields not copied by UIController, OFF_BY_DEFAULT count races, retired switch keys left in Catalog flags
metadata:
  type: feedback
  modified: 2026-11-16T04:05:12.217Z
---

Checks to add to every code review (all found by Sync's Studio runs or CI after a code PASS, 2026-11-16):

1. **New PlayerState field read by UI/init.luau?** UIController's big `UI.update` list copies fields by name. A field it doesn't list arrives nil in UI state, so the feature silently never runs. Missed twice: #4478 (playSeconds, giftNext) and #4732 (tomorrowHook). Grep UIController for the field before passing.
   **Why:** both had green specs and analyze, and only failed in Studio.
   **How to apply:** for any client PR that reads `(state :: any).X`, check `X = s.X` exists in UIController's update list.

2. **LiveFlags.spec OFF_BY_DEFAULT count.** Every PR that adds or retires an off-by-default key edits one number. Two merged PRs (#4707, #4681) each set 55 when it should be 56, and main went red (fixed by #4721). Retired keys like returnGift, indexTo70 and quietStart WERE in OFF_BY_DEFAULT (shipped by setting the stored value true), so retiring them lowers the count.
   **How to apply:** when several flag PRs are open, only ONE may be armed at a time (main does not require up-to-date branches, so two armed flag PRs turn main red). The next merges main, gets a SAME_CODE check, then is armed. Seen again 04:42 UTC Nov 16 with #4737 and #4740.

3. **Retiring a switch:** grep Catalog for `flag = "<key>"` too (achievement rows). #4728 left a_yard10's flag; Quests.spec "names only real switches" caught it.

4. **Cleanup PRs:** owners sometimes arm before the Studio step 4. Remind them to disarm until Sync passes (see [[cleanup-pr-gate]]).

6. **Always read `git diff --stat` first:** #4742 (a switch cleanup) also carried an 879-line stylua reformat of src/server/Vendor/ProfileStore.luau (the save library, in .styluaignore). Any Vendor/ change in an unrelated PR is CHANGES NEEDED.

7. **New saved ids (prize ids, item ids, limits keys):** check the save normalizer (e.g. TicketBooth.luau:248 keeps limits only for known prizes). Older servers keep running after a publish, so a buy on a new server is dropped on an old one. New ids go behind an OFF_BY_DEFAULT switch turned on after a restart (#4756 toys).

5. **Conflicting asks:** check for an open PR carrying a later Derek call before passing a Config change (#4734 re-added the 250 fish caps that #4652 removes on Derek's 23:21 UTC words).
