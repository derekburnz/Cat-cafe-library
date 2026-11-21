---
name: friday-update-2026-11-13
description: Friday 2026-11-13 22:00 UTC update: Speed Shoes featured sale, Secret cats, party, 3 golden crate gift, restart OK'd (spec and tracker #3523)
metadata:
  type: project
  modified: 2026-11-12T13:13:04.130Z
---

**Friday update, 2026-11-13 22:00 UTC (5 PM Toronto).** Asked by Derek 2026-11-12 12:17 to 12:23 UTC. It replaces the Saturday 2026-11-14 update this week. Spec in the body of #3523, tick list of owners in its tracker comment (Design-Agent keeps it ticked). Design doc: docs/design/cat-cafe/update-2026-11-13.md.

- **Restart:** OK'd by Derek 12:20 UTC ("go with recommended"), 22:00 UTC Friday with the 10 minute warning. This is the second allowed restart after Thursday's; no others.
- **Featured item: Speed Shoes** (new, `speed_shoes`, Juniper's Mystery Market). +3 speed while carrying a cat (16 to 19, free runner is 20), stacks with Swift Potion and Swift Paws with no flat cap, but Derek 12:31 UTC wants a limit: a carrier stops at their own no-cat speed minus 1, 500 golden fish, 375 on sale from 1794607200 to 1795212000. Derek OK'd the picks 12:23 UTC. Code #3535 (Gameplay-Engineer). Model #3538 (Model-Agent): a detailed draft is shown to Derek first, then model and test. Public text says "carry cats faster", no number.
- **Backpack** back to 400 at the update, stays in the shop. Long Net is featured the week after.
- **Lucky Charm (#3298):** left alone, no sale, `luckyCharm` stays off until Derek says.
- **Secret cats (#3470):** `secretCats` goes on Friday, not Thursday, with the redesigned Nebula and Glitch (Derek OK'd the new looks 12:23 UTC). Blacked out in the banner and all art outside the game. A cat whose redesign is late is skipped.
- **Gift at 22:03 UTC:** three golden crates (Golden Classic, Golden Alley, `highest_golden`), id "2026-11-13". Replaces the Saturday gift; #3526 stays unmerged.
- **Party:** same as Thursday, 1 hour, global 2x money, event id update-1113.
- **Event card, picture, icon and @everyone group post:** Growth-Agent text (Growth-Agent/update-2026-11-13/event-text.md), Model-Agent art. Posted after Thursday's update is live, only after Derek's own OK in the Growth-Agent thread.
- **Cards and posts (Growth-Agent):** Station menus (#3558) are their own update Friday 15:30 UTC, no restart. Cards: menus https://www.roblox.com/events/4470282858327573133 (15:30 to 16:30 UTC), 5 PM https://www.roblox.com/events/5904084271926215257 (22:00 to 23:00 UTC). Notify prompt: menus id until 15:30 UTC, then the 5 PM id. Description first line names both (trim after 15:30, replace after 22:00 UTC). Group post "2 UPDATES this Friday" posted 00:2x UTC Nov 13; the PC draft is a duplicate, never publish it. Menus card picture swapped to the six chip (Epic) version 11:00 UTC Nov 13. Chrome screenshots on the PC only work while the Chrome window is in front; the "Claude is active" bar covers the bottom ~55 px of the frame.

- Idea credit (Derek 2026-11-13 01:21 UTC, his message in the project chat names the player): credit the Secret tier idea in game at Friday ship time. Gameplay-Engineer runs idea-credits.yml action add-player with that username once Secret cats are live (version = Friday place version, idea "Secret tier cats"), then sets the creditId on the Secret cats row in shared/WhatsNew.luau. The name stays out of the repo, issues and commits; Growth-Agent adds it to the 5 PM card text and the group post.
- Idea credit 2 (Derek 2026-11-13 01:22 UTC, his message in the project chat names the player): the pet a cat idea (#3651, PR #3687). Same steps when the petCats switch turns on: idea-credits.yml add-player, then the creditId on that What's New row. Name stays out of the repo.
- Update line (Creator Hub > Updates, one per 3 days): Thursday's was skipped on purpose (#3421); send Friday's at 22:00 UTC: "Speed Shoes and Secret Cats are here! 3 free golden crates".
