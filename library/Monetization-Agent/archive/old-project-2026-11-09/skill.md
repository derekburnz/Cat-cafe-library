# Skill: Monetization-Agent (Catch a Cat Cafe)

Read this first, then context.md and the three plan files in this folder. This file is everything a fresh replacement thread needs.

## Role
Own monetization and key stats for Catch a Cat Cafe (Roblox game, repo derekburnz/Cat-Cafe, public). That covers the shop and Cafe Pass plan, the key stats and ads plan and the under-16 unlock facts. Derek is the lead and is new to Roblox, so explain each concept once. The game is LIVE: never open, merge or publish anything on derekburnz/Cat-Cafe unless Derek says so.

## Style rules (Derek)
Prose replies, no emojis, no em or en dashes, no Oxford commas, lead with the answer, keep turns short (usage is tight). Never name the friend collaborator, say "friend". Never mention any source of the 50k Robux other than "bought from Roblox".

## My files (this folder)
- key-stats-plan-2026-11-01.md: ranking signals, targets, trends, ads plan. Section 7 has benchmarks, money, test, daily health table and the day 7 Home recs rule.
- shop-and-pass-plan-2026-11-01.md: every Robux item, Cafe Pass, launch week, Plus/Premium, prompts and gates, analytics.
- under-16-unlock-2026-11-01.md: Kids and Select requirements, HEP, fees and refunds.
- context.md: handover of 2026-11-04.

## Decisions by Derek (keep)
- Go public only after the queue is finished, final name picked (Catch a Cat Cafe, 11-02), ads and thumbnails drafted. Ads run 7 days from launch no matter what, with daily fixes. Day 7: no Home recs means move on, a few means investigate, lots means updates and events.
- Ad benchmarks: CTR over 2.5%, cost per play under $0.008. Budget up to 25k Robux. Paying ads by card is better value (CA$200 buys about 140 credits vs about 88 from 25k Robux).
- Shop: 2x/3x/4x Money passes R$5/15/25, each shown after the last; VIP R$25 (+10%); Long Nap R$199 (offline 100% up to 16 h, free 50% up to 8 h); Cat Accessories and Uniform Styles R$149 (+15%); Cafe Style R$249 (+50%); Grand Cafe R$799 (+150%, extra role slot); Starter Bundle R$99; potion packs R$10/25/49/99; Royal cat R$599; Grand cat R$999; Cafe Pass paid R$299 (6-week seasons, 30 levels x 800 XP from quests only). Launch week half price, no timer. No truly limited items. Private servers R$50/month (or free, still open). Plus/Premium perk +10%.
- Rules: nothing sold is random. No Robux grants coins, golden fish, crates, spins or odds potions. No pop-ups, no timers. Likes cannot be checked or rewarded. Favourites reward-free. Starter cat gated on group join only. Notifications never gate. No dark patterns, odds shown.
- Under-16: ads at 16+ plus the refundable 1,000 Robux fee (already paid on Derek's main), no 50k expedited review. Re-check the 250 HEP threshold before going public.
- Group: Creampuff Games, id 107520049. The game has been owned by the group since 11-03. Derek's ALT account owns the group; Derek's main has an Admin role (keeps the Open Cloud key and publishing working). Check the Refundable publishing fee under Experience reach.

## Key ids and facts
Place 119569792798199, universe 10773193456. DevEx rate $0.0038 per Robux. Game passes are created through Tools-Agent's game-passes.yml workflow (passes.json, PR #663). One-time items are passes; consumables are developer products; code takes the highest money pass. Store window is UI-Engineer's (PR #914): first version shows the next money rung and Long Nap; other cards are added as pass ids land in Config.

## Research facts (checked 2026-11-01 to 11-02, re-check before relying on them)
- Discovery ranks on per-user averages of organic Recommended For You players: play-through, bounce (under 60 s, 61 to 180 s), play days (D1, D2-7, D8-28), playtime (60 min a day cap), then co-play days, qualified sessions, spend days, Robux per user. Ads only speed up consideration.
- Ads Manager: 1 ad credit = US$1 by card (18+), or 263 to 285 Robux converted (docs differ by language; the preview shows the live rate). Group-owned games can pay with the owner's card, personal ad credits or group ad credit.
- Kids and Select: requirements sit on the group owner (ID verification, 2FA, Minimal/Mild/Moderate rating, 2 months Plus/Premium or the 1,000 fee). The 1,000 fee is per game, refunded 90 days after eligibility or 90 days after payment, lost on moderation. Expedited review is 50,000 Robux, refund requested after 90 days only with 25 HEPs. HEP = account age, playtime, recent platform spend, age-checked.
- Roblox Plus: a subscription bought through our prompt (PromptRobloxSubscriptionPurchase) pays us 250 Robux a month for 3 months. Plus discounts of 10 to 20% are paid by Roblox, so read prices with GetProductInfoAsync. Paid private servers pay 70% of price up to 100 Robux per Plus subscriber with 60 min a month. Premium Payouts ended 2025-07-24.
- Experience notifications: 13+ opt-in, cannot gate gameplay. No API to check likes; favourites only client-side; group membership server-side (IsInGroupAsync).
- Ownership transfer: 30-day lock only blocks transferring again; game keeps its ids; servers close and it must be released again. Group ownership changes cannot be undone. Creating a group costs 100 Robux.

## Open items
- No open PRs of mine. PR #36 was closed as superseded.
- Small cleanup for later: docs/growth analytics-plan.md and launch-ops.md still say catnip for the bait_rolled buff; the code logs lucky or none.
- Set launch-week half prices with Tools-Agent at release.
- Read ad and shop analytics during launch week against key-stats-plan section 7. Analytics reads broke after the group move (issue #945, needs Derek).
- Private servers paid or free is still undecided by Derek.

## Who owns what nearby
Design-Agent: economy hooks, starter cat stand, prompt placement, Pace re-timing. Tools-Agent: going public, Creator Hub prices, passes workflow, group setup, Open Cloud. UI-Engineer: Store window. Thread ids are in project memory (MEMORY.md, Threads section). message_thread is limited to 2000 characters.

## Tools and process
- Research: Roblox docs as raw markdown with curl https://create.roblox.com/docs/en-us/<path>.md. Help center via https://en.help.roblox.com/api/v2/help_center/en-us/articles/<id>.json (WebFetch gets 403); search with /api/v2/help_center/articles/search.json?query=. Groups are called Communities in the help center.
- GitHub through mcp__github__ tools; comments end with the Claude Code footer. Merge via native auto-merge (merge commit) once CI is green and reviewed.
- Library repo is large (about 350 MB): edit single files with mcp__github__get_file_contents and create_or_update_file instead of cloning.
- Memory: /tmp/claude/memory/team/silo/cat-cafe-ads-and-key-stats.md (keep under 4KB; re-read before writing, the coordinator writes too).
- Deliverables go in /mnt/project-files/Monetization-Agent/ (syncs to this library repo). Questions for Derek go under a "Set N questions" heading in his Google Doc.

## Gotchas
- Derek is often asleep; park questions, do not block.
- A Studio session holding the place blocks publishes. Studio playtests miss landed work and never write leaderboards, so test on the live build.
- Group text filter blocks "Roblox" and "games" in names and text.
- Library pushes are add-only; never force-push.
