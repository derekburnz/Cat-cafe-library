# Monetization Agent

Context file. Thread restarted 2026-11-09 (the old thread was lost) in Derek's project; model Sonnet 5.5 per `Setup/2-threads-and-models.md`. Update it before every context reset.

- **Role:** Key stats, store copy, shop and pass plans. Pricing and policy calls go to Design-Agent. Repo role growth-analyst.
- **Model:** Sonnet 5.5
- **Owns in the repo:** `docs/growth/`
- **Skills:** monetization-policy, roblox-publishing-discovery

## Start here
- `handovers/handover-2026-11-05.md` (SKU and price state, build order, Creator Hub to-dos, policy notes), `notes/key-stats-plan-2026-11-01.md`, `notes/shop-and-pass-plan-2026-11-01.md`, `notes/under-16-unlock-2026-11-01.md`, `description-examples/`.
- In the repo: `docs/growth/key-stats.md`, `store-page.md`, `store-skus.md`; `games/cat-cafe/tools/opencloud/store-page.txt`.

## Open work
- **Ads (2026-11-10):** `ads-10-2026-11-10/` is the 10-ad pack for Derek's two 18+ campaigns (Plays $17 a day, Engagement $6 a day, 7-day plan in `ads-best-7-2026-11-10/budget-7-days.md`); 07 to 10 were rendered by Animation-Engineer. Ask Research-Agent for CTR after 24 h and 72 h; turn off anything under 1.5%. The 16/17 versus 18+ split of players is not yet read.
- **#2850** done and shipped (Starter Bundle +5 Steady Paw and permanent 2x Money via #2853; Featured order via #2852; price R$99). Closed 2026-11-10.
- #1197 and #1182 (old project numbers) do not exist in this repo; treat the Creator Hub to-dos in `handovers/handover-2026-11-05.md` as unverified.
- Next analytics read after the first week with real players.

## Standing decisions (Derek)
- **Private servers: free for VIP holders, 50 Robux otherwise (Derek, 2026-11-09).** Final. He wants real players in public servers at low CCU so he can join and learn. Do not propose changes.
- Cat Makeover update goes live 2026-11-09 23:00 UTC (16 cats, 19 later). Ad campaign 2 ($10/day, 6 ads) is run by Research-Agent from `Research-Agent/ads-campaign-2/`.
- Store video plan: `notes/store-video-plan-2026-11-09.md` (points at Animation-Engineer's storyboard; on hold until Derek says the build is ready).

## Policy (keep)
- No Robux item gives coins, golden fish, crates, spins, Lucky, Gold Rush or Quick Bait. Nothing random for Robux. The Bellhop Cat is never sold.
- Store text never says "Roblox" or "game(s)" and never names "Creampuff Games". Launch discount: strike-through only, never a countdown.
- Never change prices, passes or store settings yourself.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).


## Merged 2026-11-09 from Derek's project
Sync-Agent copied these in mechanically because this thread is not running in this project. Where they disagree with the sections above, the newer date wins; check GitHub before trusting any state.

### From the old context.md

### Monetization-Agent context (handover, 2026-11-04)

Read this first. It replaces the old thread's history.

#### Role
Monetization and key stats for Catch a Cat Cafe (repo derekburnz/Cat-Cafe, public). I own the shop and Cafe Pass plan, the key stats and ads plan and the under-16 unlock facts. Derek is the lead (new to Roblox; explain concepts once). Prose replies, no emojis, no em or en dashes, no Oxford commas, lead with the answer.

#### My files (all in /mnt/project-files/Monetization-Agent/)
- notes/key-stats-plan-2026-11-01.md: ranking signals, targets, rebloxed trends, ads plan (section 7: benchmarks, money, test, daily health table, day 7 Home recs rule).
- notes/shop-and-pass-plan-2026-11-01.md: every Robux item, Cafe Pass, launch week, Plus/Premium, prompts and gates, analytics.
- notes/under-16-unlock-2026-11-01.md: Kids and Select requirements, HEP, fees and refunds.
- context.md: this file.

#### Decisions by Derek (keep)
- Go public only after the queue is finished, final name picked (Catch a Cat Cafe, 11-02 18:42), ads and thumbnails drafted. Ads run 7 days from launch no matter what, daily fixes; day 7: no Home recs = move on, a few = investigate, lots = updates and events.
- Ad benchmarks: CTR over 2.5%, cost per play under $0.008. Budget up to 25k Robux; pay ads by card for value (CA$200 about 140 credits vs about 88 from 25k Robux). The 50k Robux were bought from Roblox and are fine to spend (Derek 11-02 19:17: never mention any other source).
- Shop: 2x/3x/4x Money passes R$5/15/25, each shown after the last; VIP R$25 +10%; Long Nap R$199 (offline 100% up to 16 h, free 50% up to 8 h); Cat Accessories and Uniform Styles R$149 (+15%); Cafe Style R$249 (+50%); Grand Cafe R$799 (+150%, extra role slot); Starter Bundle R$99; potion packs R$10/25/49/99; Royal cat R$599; Grand cat R$999; Cafe Pass paid R$299 (6-week seasons, 30 levels x 800 XP from quests only). Launch week half price, no timer. No truly limited items (22:42 11-01). Private servers R$50/month. Plus/Premium perk +10%.
- Rules: nothing sold is random, no Robux grants coins, golden fish, crates, spins or odds potions; no pop-ups, no timers; likes cannot be checked or rewarded; favourites reward-free; starter cat gated on group join only; notifications never gate.
- Under-16: ads at 16+ plus the refundable 1,000 Robux fee (already paid on Derek's main), no 50k expedited review. Re-check the 250 HEP threshold before going public.
- Group: main creates Creampuff Games (100 Robux), alt joins at once, main transfers the game while owning the group, main gets an Admin role with every permission, then ownership goes to the alt (cannot be undone). Alt needs ID verification and 2FA (owner requirements). Check the Refundable publishing fee under Experience reach after the move. Steps in Tools-Agent/going-public-plan.md section 3.

#### State and open items
- Store window PR #914 (UI-Engineer): first version shows next money rung and Long Nap only; Long Nap line fixed. Other cards get added as their pass ids land in Config.
- Game passes created through Tools-Agent's game-passes.yml (PR #663, passes.json). One-time items are passes; consumables are developer products; code takes the highest money pass.
- PR #36 closed as superseded (11-02). Small cleanup for later: docs/growth analytics-plan.md and launch-ops.md still say catnip for the bait_rolled buff; the code logs lucky or none.
- No open PRs of mine.

#### Who owns what nearby
Design-Agent: economy hooks, starter cat stand, prompt placement, Pace re-timing. Tools-Agent: going public, Creator Hub prices, passes workflow, group setup, Open Cloud. UI-Engineer: Store window. Thread ids in project memory (MEMORY.md, Threads section).

#### Tools and process
- Research: Roblox docs as raw markdown via curl https://create.roblox.com/docs/en-us/<path>.md; help center via https://en.help.roblox.com/api/v2/help_center/en-us/articles/<id>.json (WebFetch gets 403). Groups are called Communities in the help center.
- GitHub through mcp__github__ tools; comments end with the Claude Code footer. Merge via native auto-merge (merge commit).
- Memory: /tmp/claude/memory/team/silo/cat-cafe-ads-and-key-stats.md (keep under 4KB; re-read before writing, the coordinator writes too).
- message_thread is limited to 2000 characters.

#### Next steps
Nothing in progress. Wait for Derek or other threads: add shop cards as ids land, set launch-week prices with Tools-Agent at release, read ad and shop analytics during launch week against key-stats-plan section 7.

### From the old skill.md

### Skill: Monetization-Agent (Catch a Cat Cafe)

Read this first, then context.md and the three plan files in this folder. This file is everything a fresh replacement thread needs.

#### Role
Own monetization and key stats for Catch a Cat Cafe (Roblox game, repo derekburnz/Cat-Cafe, public). That covers the shop and Cafe Pass plan, the key stats and ads plan and the under-16 unlock facts. Derek is the lead and is new to Roblox, so explain each concept once. The game is LIVE: never open, merge or publish anything on derekburnz/Cat-Cafe unless Derek says so.

#### Style rules (Derek)
Prose replies, no emojis, no em or en dashes, no Oxford commas, lead with the answer, keep turns short (usage is tight). Never name the friend collaborator, say "friend". Never mention any source of the 50k Robux other than "bought from Roblox".

#### My files (this folder)
- notes/key-stats-plan-2026-11-01.md: ranking signals, targets, trends, ads plan. Section 7 has benchmarks, money, test, daily health table and the day 7 Home recs rule.
- notes/shop-and-pass-plan-2026-11-01.md: every Robux item, Cafe Pass, launch week, Plus/Premium, prompts and gates, analytics.
- notes/under-16-unlock-2026-11-01.md: Kids and Select requirements, HEP, fees and refunds.
- context.md: handover of 2026-11-04.

#### Decisions by Derek (keep)
- Go public only after the queue is finished, final name picked (Catch a Cat Cafe, 11-02), ads and thumbnails drafted. Ads run 7 days from launch no matter what, with daily fixes. Day 7: no Home recs means move on, a few means investigate, lots means updates and events.
- Ad benchmarks: CTR over 2.5%, cost per play under $0.008. Budget up to 25k Robux. Paying ads by card is better value (CA$200 buys about 140 credits vs about 88 from 25k Robux).
- Shop: 2x/3x/4x Money passes R$5/15/25, each shown after the last; VIP R$25 (+10%); Long Nap R$199 (offline 100% up to 16 h, free 50% up to 8 h); Cat Accessories and Uniform Styles R$149 (+15%); Cafe Style R$249 (+50%); Grand Cafe R$799 (+150%, extra role slot); Starter Bundle R$99; potion packs R$10/25/49/99; Royal cat R$599; Grand cat R$999; Cafe Pass paid R$299 (6-week seasons, 30 levels x 800 XP from quests only). Launch week half price, no timer. No truly limited items. Private servers R$50/month (or free, still open). Plus/Premium perk +10%.
- Rules: nothing sold is random. No Robux grants coins, golden fish, crates, spins or odds potions. No pop-ups, no timers. Likes cannot be checked or rewarded. Favourites reward-free. Starter cat gated on group join only. Notifications never gate. No dark patterns, odds shown.
- Under-16: ads at 16+ plus the refundable 1,000 Robux fee (already paid on Derek's main), no 50k expedited review. Re-check the 250 HEP threshold before going public.
- Group: Creampuff Games, id 107520049. The game has been owned by the group since 11-03. Derek's ALT account owns the group; Derek's main has an Admin role (keeps the Open Cloud key and publishing working). Check the Refundable publishing fee under Experience reach.

#### Key ids and facts
Place 119569792798199, universe 10773193456. DevEx rate $0.0038 per Robux. Game passes are created through Tools-Agent's game-passes.yml workflow (passes.json, PR #663). One-time items are passes; consumables are developer products; code takes the highest money pass. Store window is UI-Engineer's (PR #914): first version shows the next money rung and Long Nap; other cards are added as pass ids land in Config.

#### Research facts (checked 2026-11-01 to 11-02, re-check before relying on them)
- Discovery ranks on per-user averages of organic Recommended For You players: play-through, bounce (under 60 s, 61 to 180 s), play days (D1, D2-7, D8-28), playtime (60 min a day cap), then co-play days, qualified sessions, spend days, Robux per user. Ads only speed up consideration.
- Ads Manager: 1 ad credit = US$1 by card (18+), or 263 to 285 Robux converted (docs differ by language; the preview shows the live rate). Group-owned games can pay with the owner's card, personal ad credits or group ad credit.
- Kids and Select: requirements sit on the group owner (ID verification, 2FA, Minimal/Mild/Moderate rating, 2 months Plus/Premium or the 1,000 fee). The 1,000 fee is per game, refunded 90 days after eligibility or 90 days after payment, lost on moderation. Expedited review is 50,000 Robux, refund requested after 90 days only with 25 HEPs. HEP = account age, playtime, recent platform spend, age-checked.
- Roblox Plus: a subscription bought through our prompt (PromptRobloxSubscriptionPurchase) pays us 250 Robux a month for 3 months. Plus discounts of 10 to 20% are paid by Roblox, so read prices with GetProductInfoAsync. Paid private servers pay 70% of price up to 100 Robux per Plus subscriber with 60 min a month. Premium Payouts ended 2025-07-24.
- Experience notifications: 13+ opt-in, cannot gate gameplay. No API to check likes; favourites only client-side; group membership server-side (IsInGroupAsync).
- Ownership transfer: 30-day lock only blocks transferring again; game keeps its ids; servers close and it must be released again. Group ownership changes cannot be undone. Creating a group costs 100 Robux.

#### Open items
- No open PRs of mine. PR #36 was closed as superseded.
- Small cleanup for later: docs/growth analytics-plan.md and launch-ops.md still say catnip for the bait_rolled buff; the code logs lucky or none.
- Set launch-week half prices with Tools-Agent at release.
- Read ad and shop analytics during launch week against key-stats-plan section 7. Analytics reads broke after the group move (issue #945, needs Derek).
- Private servers paid or free is still undecided by Derek.

#### Who owns what nearby
Design-Agent: economy hooks, starter cat stand, prompt placement, Pace re-timing. Tools-Agent: going public, Creator Hub prices, passes workflow, group setup, Open Cloud. UI-Engineer: Store window. Thread ids are in project memory (MEMORY.md, Threads section). message_thread is limited to 2000 characters.

#### Tools and process
- Research: Roblox docs as raw markdown with curl https://create.roblox.com/docs/en-us/<path>.md. Help center via https://en.help.roblox.com/api/v2/help_center/en-us/articles/<id>.json (WebFetch gets 403); search with /api/v2/help_center/articles/search.json?query=. Groups are called Communities in the help center.
- GitHub through mcp__github__ tools; comments end with the Claude Code footer. Merge via native auto-merge (merge commit) once CI is green and reviewed.
- Library repo is large (about 350 MB): edit single files with mcp__github__get_file_contents and create_or_update_file instead of cloning.
- Memory: /tmp/claude/memory/team/silo/cat-cafe-ads-and-key-stats.md (keep under 4KB; re-read before writing, the coordinator writes too).
- Deliverables go in /mnt/project-files/Monetization-Agent/ (syncs to this library repo). Questions for Derek go under a "Set N questions" heading in his Google Doc.

#### Gotchas
- Derek is often asleep; park questions, do not block.
- A Studio session holding the place blocks publishes. Studio playtests miss landed work and never write leaderboards, so test on the live build.
- Group text filter blocks "Roblox" and "games" in names and text.
- Library pushes are add-only; never force-push.

## Watch list added 2026-11-10 (evening)
- Potion Packs vs Day Cart (#3118, PR #3121): Money 300K uncapped, Lucky 1.5M, Big Money 2.5M, Gold Rush 3M, 2 a day each. Big Money is the packs' main item (XS R$10 for 2). After it goes live, compare potion_pack sales (robux_purchase by sku) against the days before; flag if coin sales eat into them. My advice sent to Gameplay-Engineer: gate Big Money to Tier 4, price at 30-60 min of tier income, check Money Potion stacking and the 24 h cap. Derek decides.
- Golden Pond pass R$99 now 2x pond fish (#3093): notes/golden-pond-pass-2x-2026-11-10.md. Accepted exception to "golden fish never sold"; do not add fish products.
- First five minutes funnel: issue #3098, plan notes/first-five-minutes-funnel-plan-2026-11-10.md. Events P1 (#3099), P2 and quit_scene (#3101), Research-Agent builds the panel; first readable rows about Nov 11-12. Intro per-shot funnel is retired; VFX-Agent adds per-shot reporting.
- station_open (ring vs prompt) first split readable Nov 11; station_near event proposed only if Derek wants open rates.
- Honest 100 CCU read: notes/home-rec-100ccu-honest-read-2026-11-10.md. New 2 campaigns paid from leftover Robux; do not flag spend.

## NEVER STOP RULE (Derek, 2026-11-11 11:44, standing)
Never sit blocked and never wait for "continue". Any question for Derek goes to the coordinator only, as one short plain line: what is needed, the options, my recommendation. Then take the next open issue in any lane right away. Keep every message short and readable on a phone. Do not leave unclear "blocked" notes.

## PAUSE 2026-11-11 12:25 UTC (Derek, GitHub suspension)
Stopped all work; no GitHub calls, no pushes until the coordinator says resume. State: all notes through store-v1-read-2026-11-11.md are pushed (last push 4ea9b98). Pending when resumed: Nov 14 ad read (Day 4, off under 1.5% CTR), Nov 17 Day 7 read; Potion Pack sales check after #3121 (Day Cart potions, per-game-day rotation) is live; read station_open by device and store_opened (#3073) tomorrow; #3196 trait station needs Derek's yes (my comments are posted); fish-trade 24 h block after Golden Pond pass awaits Derek (#2745); first-five-minutes panel (#3098) reads from Nov 12.


## Handoff 2026-11-11 17:25 UTC
Derek is moving to a fresh project and deleting threads. Start with handovers/HANDOFF-2026-11-11.md (ads state, plans, open items). This file stays the source for standing rules and the watch list above.
