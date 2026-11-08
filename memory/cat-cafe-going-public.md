---
name: cat-cafe-going-public
description: Derek's gate for making Cat Cafe public (finish, final name, ads and thumbnails first), group transfer redo list and ad budget math, 2026-11-01 and 11-02
metadata:
  type: project
  modified: 2026-11-03T01:40:00.000Z
---

Derek, 2026-11-01 22:32 UTC (answers to Monetization-Agent):
- Going public: "Lets finish the game decide on final name draft ads and thumbnails before we start making it public". The experience stays private until then.
- Ad budget: up to 25,000 of his incoming 50,000 Robux if the stats look promising, or a card if that is cheaper than about CA$200.
- He will move the game under a Roblox group.
- Derek 2026-11-01 22:59 (Design-Agent thread): "Finish all updates currently queued before release and I will run ads immediately"; ads run the first week, with daily fixes and stat checks, then decide. So release day = the day the queue empties, and the ads start that day. Everything not needing a public game (name, art, group transfer while private, ID check and 2FA, questionnaire, ad money, campaign drafted with start date) is done in parallel: plan section 6.

Plan file: /mnt/project-files/Tools-Agent/going-public-plan.md (Tools-Agent). Key facts:
- Ads Manager creative: thumbnails only, up to 10 per campaign, 16:9.
- Robux to ad credits about 285 per credit; 25k Robux is about US$88.
- A group-owned game's campaign can be paid by card, personal or group ad credit.
- Transfer keeps the universe and place ids. Servers close, game goes private; another transfer locked 30 days.
- CHANGED 11-02 18:51 (Derek): MAIN creates Creampuff Games (100 Robux from main's balance), alt joins at once, main transfers the game while owning the group, main gets an Admin role with every permission, then ownership goes to the alt (cannot be undone). The 1,000 fee was already paid on main; check Refundable publishing fee after the move. Plan section 3. After: recheck every workflow on the key; sound and picture ids shared with the universe (#913, rerun asset-permissions after new uploads).
- Under-16 unlock (Derek chose 2026-11-01 22:49): pay the refundable 1,000 Robux publishing fee at going public, aim the first ad test at age-checked 16+, check Creator Hub Audience Reach daily until 250 highly engaged plays (60 days). Owner needs ID check and 2FA. Plan section 5; facts in Monetization-Agent/under-16-unlock-2026-11-01.md.
- 11-02: the 50k Robux were bought from Roblox, fine for fees; ads by card. GROUP MADE 11-03 00:27: id 107520049 (roblox.com/communities/107520049), page shows By Icecloak; art and text in Tools-Agent/group-creampuff/; Roblox moderates group text with the word "Roblox".
- TRANSFERRED 2026-11-03 01:31: Derek accepted the experience transfer to Creampuff Games (same universe 10773193456 and place 119569792798199). The user-owned Open Cloud key still works on the group game (store-media list run 41560253879 passed 01:31). Transfer revokes user permissions; access now comes from group roles. Collaborator role setup (Developer role: edit and publish, play, analytics; no revenue, API keys or roles); Config.GroupId still 0 until Derek decides the starter cat gate; ownership to the alt stays last.
- 02:00 Derek sent the group ownership request to the alt. 02:03 the user-owned key lost access (publish 401 Unauthorized to update place, run-luau 403): main is no longer owner. FIXED 02:05: Derek (alt, now owner) put main on Admin with full permissions; key works again (run-luau, store-media, publish v176 02:07). If a user key ever loses access again, check main's group role first.

**Why:** going public, the group and ads span several threads and days; the next thread should not re-research the order or the money math.
**How to apply:** start store art and ad thumbnails only after Derek picks the final name. Related: [[cat-cafe-store-art]], [[cat-cafe-name]], [[cat-cafe-merge-publish]], [[cat-cafe-growth-research]].
