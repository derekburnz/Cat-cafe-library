# Going public: name, ad thumbnails, group and ad budget

Derek, 2026-11-01 22:32 UTC, answering Monetization-Agent: "Lets finish the game decide on final name draft ads and thumbnails before we start making it public". Then at 22:59: "Finish all updates currently queued before release and I will run ads immediately ... you run ads first week of release and while patching/bug fixing you watch stats and decide what to do after that week and if you should continue".

So release day is the day the queue empties, and the ads start that same day. Everything that doesn't need a public game gets done while the queue is still being worked (section 6):

1. Finish every queued update.
2. In parallel: pick the final name, make the store art and ad thumbnails, set up the group and move the experience to it, do the account checks and the questionnaire, and draft the ad campaign.
3. Release day: go public, pay the 1,000 Robux fee (section 5), and start the ads at age-checked players 16 and over.
4. A week of ads with daily fixes, then the go or stop call.

The experience stays private until release day.

## 1. Final name

- **Decided 2026-11-02 18:42: Catch a Cat Cafe** (no hyphens, plain Cafe; Research-Agent/game-names-2026-11-02.md). "Cat Cafe" alone was crowded in Roblox search (docs/growth/comps.md). Codes, the group, the store page and the ads all carry the title, so it has to be settled first (docs/growth/launch-ops.md).
- Work: Design-Agent and growth draw up a shortlist. For each name, check Roblox search, group names and code-guide sites for clashes, and give one line on the feel. Derek picks.
- When the name lands:
  - The store page title and description come from the repo file `games/cat-cafe/tools/opencloud/store-page.txt` through the `store-page` workflow (Tools-Agent, 2026-11-02: Roblox keeps them on the root place, which the key can update).
  - The Alley mural label and the prose in the repo change through a PR.
  - The group takes the same name.
  - Code names (`CatCafe*`, the `cat-cafe` slug) stay as they are.

## 2. Store art and ad thumbnails (Tools-Agent, after the name)

- The ad creative in Ads Manager is thumbnails only: up to 10 per campaign, 16:9, shown on the Home page as Sponsored and rotated evenly. So one batch of art serves both the store page and the ads.
- Plan: re-render the five 2026-10-28 thumbnail candidates (`store-pictures-2026-10-28/`, picks A PeekFriends and B GoldCats) and three icon candidates with the final title. Add two 16:9 shots of the live game (a carry home with the Cat Cannon, a gold cat catch) so the ads can test art against gameplay.
  - Size: 1920x1080.
  - Players are shown as the real Roblox avatar, as front-page games do (Derek 2026-11-02 16:51), never a hand-built lookalike.
  - Our own cats and names only.
- Uploads: the Home page test pictures and the icon go up from the repo (`store-media` workflow); the English store page gallery goes up by hand in Creator Hub (Roblox refuses key uploads for the source language). Ad thumbnails go up in Ads Manager's asset library.
- Each campaign runs about 5 thumbnails, so Ads Manager's rotation shows which one pulls clicks.

## 3. Roblox group setup (Derek changed the order 2026-11-02 18:51: the main creates the group and moves the game in, then hands the group to the alt and keeps a full-permission role)

Checked 2026-11-02 against Roblox's current pages ([experience ownership transfer](https://create.roblox.com/docs/projects/experience-ownership-transfer), [manage API keys](https://create.roblox.com/docs/cloud/auth/api-keys), help article 203313810 on group ownership). Steps in order; all of them can happen while the game is private. Derek (18:51): the main and the alt may share the same real ID.

1. **The alt account.** Verify its email, turn on two-step verification and do the government ID age check. The Kids and Select page puts the ID check, 2FA and the fee or subscription on the account that owns the group (section 5), so the alt needs all three before it takes the group.
2. **Create the group on the main.** Name **Creampuff Games** (the group can be renamed later). Roblox charges 100 Robux, which can come from the main's balance. Set the description to carry the game link and limit wall posts to members above Guest.
3. **The alt joins the group at once.** Unofficial guides say a new owner must have been a member for 30 days; nothing official says so, so the alt joins on day one in case.
4. **Transfer the game while the main still owns the group.** Signed in as the main: Creator Hub > Creations > the game > Configure > Settings > Initiate ownership transfer > pick the group > type the name > Initiate, then accept for the group (the main owns it, so it can). The transfer page only needs the sender to be able to publish to the group, which the owner can. Roblox then makes the game private and closes its servers (it is private already), keeps the universe id, place id and URL, removes the card on the experience, and blocks another transfer for 30 days (making it public again is not blocked). A request expires after 7 days. Our code has no private ModuleScripts, InsertService loads or packages, which the transfer page asks about.
5. **Make an Admin role for the main.** Configure Community > Roles: a role with every permission (at least Edit and publish all group experiences, analytics, monetization for passes and products, data stores and API keys), assigned to the main. This keeps Studio on the PC (signed in as the main), the Studio MCP and the Open Cloud key working after the handover.
6. **Hand ownership to the alt.** Signed in as the main: Configure Community > Information (Group owner) > pick the alt. Help article 203313810 says this cannot be undone, so check step 5's role first.
7. **The 1,000 Robux fee.** Derek already paid it on the main. Roblox's pages don't say whether a paid fee follows the game into a group. After the move, look at Creator Hub > the game > Audience (Experience reach) > Refundable publishing fee: if it shows paid, nothing more to do; if it asks again, the alt pays it at release (section 5). The fee on the main is refunded either way unless the game is moderated.
8. **Open Cloud key.** Roblox's API keys page now says a key's access "is determined by the permissions of the user who owns it" and reaches group games "where they have the appropriate role", and the transfer page says transfers often don't affect keys. So the current `Cat Cafe GitHub` key on Derek's main should keep working if his role from step 5 covers each permission. Tools-Agent checks right after the transfer: publish (Saved version), smoke test, restart, bug-reports.yml, analytics.yml, game-passes.yml list, store-media.yml list. If any answers 403, make a key on the alt (or a dedicated automation account Roblox recommends) with the same permissions as setup-guide steps 15, 17 and 19 to 23 and replace the GitHub secret `ROBLOX_PUBLISH_KEY`. Group-owned keys are being folded into user keys (Roblox announced, then deferred, the change), so prefer a user key.
9. **Sounds and images** (Research-Agent 11-02): the 139 uploaded ids the code uses (90 sounds, 49 pictures) were uploaded under Derek's user, creator id 40908216, and stay his. User-owned audio plays only in experiences it is shared with, and images may need the same. Right after the transfer, check on a Saved (not Published) version: play in Studio, listen to each cue group and watch the Output for asset permission errors and blank icons. Done ahead of the transfer on 2026-11-02 22:01: the `asset-permissions` workflow (PR #913) shared all 139 ids the code uses with the experience through Open Cloud ("Granted 139, not ours 0, failed 0"; the key already had the scope). The experience keeps its id through the move, so this check should come back clean; run `grant` again after any new uploads. Anything still silent or blank: grant the experience access in Creator Hub (Creations > the asset > Permissions) or re-upload under the group and swap the ids. Then point upload-image.yml and upload-audio.yml at the group's creator id. The game uses no uploaded animations.
10. **Data stores, passes and products** belong to the universe, which keeps its id. The transfer page doesn't say so outright, so check: read a save with the Debug bridge, run bug-reports.yml and game-passes.yml list.
11. **Group perks in code**: Gameplay-Engineer sets `Config.GroupId` to the new group's id (107520049, made 2026-11-03 00:27), which turns on the group code (CodeService), the Regulars Board bonus and the free starter cat's group-join gate.
12. **Money**: earnings go to group funds. The alt pays Derek out from the group (Group > Revenue > Payouts), then he cashes out (DevEx) from his own account. Existing private server subscriptions pay the group without the revenue split; new ones follow it.

## 4. Ad budget (Derek: up to 25,000 of his 50,000 Robux if the stats look good, or a card if that's cheaper than about CA$200)

- Robux turn into ad credits at about 285 Robux per credit (Roblox's English docs; other languages say 263, and Ads Manager shows the live rate before you confirm). The conversion is permanent, and credits only buy ads.
- 25,000 Robux is about 88 ad credits, which is about US$88, or about CA$122 at today's rate (assuming one credit pays for one US dollar of ads, as the Ads API budgets in US dollars).
- CA$200 on a card is about US$144 of ads. A card needs an 18+ account; the first campaign charges a US$5 deposit.
- Which is cheaper depends on where the 50,000 Robux come from:
  - **Bought Robux** can't be cashed out. A card is the better value for ads: CA$200 buys about 140 credits of ads against about 88 from 25,000 Robux.
  - **Earned Robux** (from sales) can be cashed out. 25,000 of them would be worth about US$95 through DevEx ($0.0038 each), yet they buy only about US$88 of ads. Spending them would also leave 25,000, which is below DevEx's 30,000 minimum. If he plans to cash out, the card is the better deal.
- The group transfer doesn't block personal funding. Ads Manager (checked 2026-11-01): "You can pay for campaign budgets using either your debit or credit card on file, or your personal ad credit balance. For group-owned games, you can also select the group's ad credit balance." So Derek's own Robux, converted to his personal ad credit, or his card, can pay for the group game's campaign. (Corrected 2026-11-01 23:05; the first version of this plan said only group ad credit could. Confirmed again 2026-11-02 from create.roblox.com/docs/production/promotion/ads-manager: group ad credit is an extra option, not the only one.)
- Ad credit can't be bought with a card. A card pays a campaign directly, and the first campaign charges a US$5 deposit. Robux turn into credit only by converting them, which is permanent.
- Spend plan: Derek's notes say 30k to 60k Robux for 1 to 2 weeks. Start with a 7-day lifetime budget and 5 thumbnails. Read results daily with analytics.yml (funnel drop-off, D1) and fix the worst step each day, as his notes ask.
- Targeting: until the game passes Roblox's evaluation (section 5), only age-checked players 16 and over can see it, so aim the first campaign at 16+. Its D1 and playtime numbers will come from older players.

## 5. Reaching players under 16 (Derek chose 2026-11-01 22:49: ads plus the 1,000 Robux fee, no 50k expedited review)

Facts from Monetization-Agent (`Monetization-Agent/under-16-unlock-2026-11-01.md`, Roblox's Kids and Select and Publish pages, both updated 2026-10-30):

- A new public game starts in a trial phase that only age-checked players 16 and over can see. It opens to Roblox Kids (5 to 8) and Roblox Select (9 to 15) after 250 unique plays from highly engaged age-checked players within 60 days.
- The owner account needs government ID age verification and two-step verification, a Minimal, Mild or Moderate maturity rating, and either 2 months of Plus or Premium or the 1,000 Robux fee.

What we do:

1. **The 1,000 Robux publishing fee.** Derek paid it on the main before the group move (2026-11-02). Section 3 step 7 checks after the move whether it still counts; if Roblox asks again, the alt (the group owner, with the ID check and two-step verification from section 3 step 1) pays it at release from any Robux. It is refundable unless the game is moderated.
2. **Aim the first ad test at age-checked 16+** (section 4).
3. **Check the Audience Reach dashboard daily** (Creator Hub > the experience > Audience Reach) until it shows 250 highly engaged plays. Read it next to analytics.yml each morning of the ad test.
4. **Re-check the threshold before launch** on the Kids and Select page (https://create.roblox.com/docs/production/publishing/kids-and-select). It says 250 today; Derek heard it may drop to 100.
5. No 50,000 Robux expedited review. It would lock the ad budget for at least 90 days.

## 6. Release day readiness (Derek 22:59: ads start the day the queue empties)

Do all of this while the game is still private, so release day is only a switch and a start button.

| # | Ready before release | Who | Notes |
|---|---|---|---|
| 1 | Final name | Derek, from Design-Agent's shortlist | Blocks 2, 3 and 7 |
| 2 | Store icon and thumbnails, plus 5 ad thumbnails (16:9, 1920x1080) | Tools-Agent renders within about a day of the name; Derek uploads | Store art goes up in Creator Hub (works while private); ad art goes in the Ads Manager asset library |
| 3 | Group made on the main (Creampuff Games, id 107520049, done 2026-11-03 00:27), the alt joins, experience transferred, and steps 5 to 9 of section 3 done and checked | Derek (alt and main) at Creator Hub; Tools-Agent checks every workflow on the key; Gameplay-Engineer sets `Config.GroupId` | Do it now: the transfer closes servers and makes the game private, which costs nothing before release and would cost a launch day after. The 30-day lock doesn't matter before launch |
| 4 | Owner account: government ID age check and 2-step verification | Derek | Needed for the under-16 path. A card also needs 18+ (a US$1 hold verifies it) |
| 5 | Full Maturity and Compliance Questionnaire, aiming for Minimal or Mild | Derek, with Design-Agent's answers | Kids accounts (5 to 8) only see Minimal or Mild |
| 6 | Ad money ready: Robux converted to personal ad credit, or a card on file | Derek (question 1) | Converting is permanent, and the screen shows the rate first |
| 7 | Campaign drafted: 7-day lifetime budget, about 5 thumbnails, start date set to release day | Derek in Ads Manager, from Monetization-Agent's ad test plan | Campaigns go live only after Roblox moderation approves them, so submit a day early with the start date set. If Ads Manager won't let a private game be picked, submit at release and expect a delay of a few hours |
| 8 | QA's ready-for-ads list ticked (fixing-phase plan section 2) | QA-Planner | Smoke test green three days running, among other items |
| 9 | Daily reads running | Tools-Agent | `analytics.yml` and `bug-reports.yml` every morning (PR #618). The analytics read needs setup step 20 |

Release day:
1. The last queued merge is published with the restart countdown (setup step 21 lets players see the warning). The smoke test is green.
2. Derek: Creator Hub > the experience > make it Public, then pay the 1,000 Robux fee when prompted (section 5).
3. The campaign starts (it is approved already, or gets submitted now).
4. Each morning for the week: analytics.yml (funnel loss, D1), bug reports, the Audience Reach dashboard, and one fix for the worst funnel step, published the same day (QA's fixing phase).
5. Day 7 or 8: the go or stop table in Monetization-Agent's key-stats plan section 7 decides whether to keep paying for ads.

## Questions for Derek (park in the next set)

1. ~~Are the 50,000 Robux earned or bought?~~ Answered 11-02: bought from Roblox; a card is still the better value for ads (section 4).
2. ~~OK to make the group and move the game to it now, while it is still private?~~ Answered 11-02 15:32: yes, on an alt account; section 3 has the steps.
3. ~~Group name?~~ Answered 11-02: Creampuff Games for now.
