---
name: menu-theme-black
description: Station menu theme: Derek switched from near black to the old cocoa brown at 17:32 UTC Nov 13 (#3965); build menus on MenuFamily.pal/card
metadata:
  type: project
  modified: 2026-11-13T17:37:04.607Z
---
Derek 2026-11-13 16:17 UTC: doesn't like the purple menu theme, wants black or the old colour and a cleaner redesign of every station and menu (#3965, tracker #3961).

Design-Agent picked near black (picture Design-Agent/for-derek-2026-11-13/menu-theme-choice.png; Derek can say "3" for the old cocoa). MenuFamily.PALETTE body 1E1C22, cards 2D2A32, line 3D3943, BULBS = 0; RollBoard charcoal too. Cream cards unchanged. Ships in the PR with #3924 cat menu and #3912 PC left side.

**Update 2026-11-13 17:32 UTC:** Derek: "do the old colour for menus". Brown (old cocoa) replaces the near black; Design-Agent changes the MenuFamily tokens, so screens built on MenuFamily.pal/card follow without edits. Done in PR #3982 (PALETTE = table.clone(Theme.dark), RollBoard cocoa 3F332E; picture Design-Agent/for-derek-2026-11-13/menus-cocoa.png). The black from #3944 merged before his message, so it is live until #3982 publishes. Derek 17:33: "test on studio before making public": every menu PR gets Review-QA's Studio pass before it is armed (menuFamily is on live). GE holds the menus restart until #3982 publishes.

**Why:** his own words; violet read as cluttered.

**How to apply:** every menu rework uses MenuFamily.pal / MenuFamily.card, never hard-coded violet hex. Model-Agent's batch mocks are violet: build their layout, not their colours.

Next areas picked 16:41 UTC (#3934): Snowy Mountain first, Theme Park / Water Park, Medieval; Beach dropped. See [[idea-credits-players]].
