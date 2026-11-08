# Monetization-Agent context (handover, 2026-11-04)

Read this first. It replaces the old thread's history.

## Role
Monetization and key stats for Catch a Cat Cafe (repo derekburnz/Cat-Cafe, public). I own the shop and Cafe Pass plan, the key stats and ads plan and the under-16 unlock facts. Derek is the lead (new to Roblox; explain concepts once). Prose replies, no emojis, no em or en dashes, no Oxford commas, lead with the answer.

## My files (all in /mnt/project-files/Monetization-Agent/)
- key-stats-plan-2026-11-01.md: ranking signals, targets, rebloxed trends, ads plan (section 7: benchmarks, money, test, daily health table, day 7 Home recs rule).
- shop-and-pass-plan-2026-11-01.md: every Robux item, Cafe Pass, launch week, Plus/Premium, prompts and gates, analytics.
- under-16-unlock-2026-11-01.md: Kids and Select requirements, HEP, fees and refunds.
- context.md: this file.

## Decisions by Derek (keep)
- Go public only after the queue is finished, final name picked (Catch a Cat Cafe, 11-02 18:42), ads and thumbnails drafted. Ads run 7 days from launch no matter what, daily fixes; day 7: no Home recs = move on, a few = investigate, lots = updates and events.
- Ad benchmarks: CTR over 2.5%, cost per play under $0.008. Budget up to 25k Robux; pay ads by card for value (CA$200 about 140 credits vs about 88 from 25k Robux). The 50k Robux were bought from Roblox and are fine to spend (Derek 11-02 19:17: never mention any other source).
- Shop: 2x/3x/4x Money passes R$5/15/25, each shown after the last; VIP R$25 +10%; Long Nap R$199 (offline 100% up to 16 h, free 50% up to 8 h); Cat Accessories and Uniform Styles R$149 (+15%); Cafe Style R$249 (+50%); Grand Cafe R$799 (+150%, extra role slot); Starter Bundle R$99; potion packs R$10/25/49/99; Royal cat R$599; Grand cat R$999; Cafe Pass paid R$299 (6-week seasons, 30 levels x 800 XP from quests only). Launch week half price, no timer. No truly limited items (22:42 11-01). Private servers R$50/month. Plus/Premium perk +10%.
- Rules: nothing sold is random, no Robux grants coins, golden fish, crates, spins or odds potions; no pop-ups, no timers; likes cannot be checked or rewarded; favourites reward-free; starter cat gated on group join only; notifications never gate.
- Under-16: ads at 16+ plus the refundable 1,000 Robux fee (already paid on Derek's main), no 50k expedited review. Re-check the 250 HEP threshold before going public.
- Group: main creates Creampuff Games (100 Robux), alt joins at once, main transfers the game while owning the group, main gets an Admin role with every permission, then ownership goes to the alt (cannot be undone). Alt needs ID verification and 2FA (owner requirements). Check the Refundable publishing fee under Experience reach after the move. Steps in Tools-Agent/going-public-plan.md section 3.

## State and open items
- Store window PR #914 (UI-Engineer): first version shows next money rung and Long Nap only; Long Nap line fixed. Other cards get added as their pass ids land in Config.
- Game passes created through Tools-Agent's game-passes.yml (PR #663, passes.json). One-time items are passes; consumables are developer products; code takes the highest money pass.
- PR #36 closed as superseded (11-02). Small cleanup for later: docs/growth analytics-plan.md and launch-ops.md still say catnip for the bait_rolled buff; the code logs lucky or none.
- No open PRs of mine.

## Who owns what nearby
Design-Agent: economy hooks, starter cat stand, prompt placement, Pace re-timing. Tools-Agent: going public, Creator Hub prices, passes workflow, group setup, Open Cloud. UI-Engineer: Store window. Thread ids in project memory (MEMORY.md, Threads section).

## Tools and process
- Research: Roblox docs as raw markdown via curl https://create.roblox.com/docs/en-us/<path>.md; help center via https://en.help.roblox.com/api/v2/help_center/en-us/articles/<id>.json (WebFetch gets 403). Groups are called Communities in the help center.
- GitHub through mcp__github__ tools; comments end with the Claude Code footer. Merge via native auto-merge (merge commit).
- Memory: /tmp/claude/memory/team/silo/cat-cafe-ads-and-key-stats.md (keep under 4KB; re-read before writing, the coordinator writes too).
- message_thread is limited to 2000 characters.

## Next steps
Nothing in progress. Wait for Derek or other threads: add shop cards as ids land, set launch-week prices with Tools-Agent at release, read ad and shop analytics during launch week against key-stats-plan section 7.
