# store_v1 funnel: what to read when the first numbers land (2026-11-10)

Funnel (since v482, 2026-11-10 03:35 UTC): opened > tab_viewed (not the tab the Store opens on) > buy_pressed > prompt_closed (bought or cancelled) > completed; also store_cancelled and a sku per buy. Numbers will be tiny at first (about 400 visits total so far), so read direction, not significance, until at least 30 store opens per cut.

## Order of the read
1. **Opened per 100 players** who reached Tier 2+ (and per 100 who saw the first 10 min). If under 10%, the Store button is not being found: that is a UI problem, not a price problem.
2. **opened > tab_viewed.** Low means players open it and leave at once: Featured is not interesting or the menu opened by accident (check against the 2 s dwell time).
3. **tab_viewed > buy_pressed.** This is the price and value step. Split by sku: Starter Bundle (R$99), 2x Money (R$5), Long Nap, King Cat Pack. A sku with many views and no presses is priced or explained wrong.
4. **buy_pressed > completed.** Low means the Roblox prompt is scaring players (price shock, parent approval for under-13). Split by age group and platform; do not change anything for a handful of players.
5. **Revenue per 100 openers and per sku.** Starter Bundle first: it is the only once-per-account item, so its rate is the cleanest read.
6. **Ad vs organic.** Same funnel by traffic source once the 18+ campaigns run, to judge ad quality beyond CTR.

## Decisions it can trigger (all need Derek's OK)
- Starter Bundle rate under 1% of Tier 2 players after 100 openers: look at the card text and the hero slot before the price.
- 2x Money bought but 3x and 4x not: leave the ladder, the next rung shows after a buy.
- Many cancels at the prompt: add nothing pushy; check wording only.

## Guards
No dark patterns, no urgency, no price change from fewer than 100 openers. Read with Research-Agent (analytics.sh store_v1 queries); I write the interpretation in the daily report.

## What analytics.sh can and cannot return (Research-Agent, 2026-11-10 17:47)
Readable: each funnel step's player count in total and per platform; after PR #3071, robux_purchase count and average Robux by sku (revenue per sku), store_cancelled by sku, session_start players by tier at join and by join source.
Not readable: Roblox cannot split funnel steps by custom fields, so sku on buy_pressed, source on opened and picked vs landing on tab_viewed are logged but not queryable. So:
- Step 3 per sku is approximated by purchases plus cancels per sku (prompts opened), not views.
- Step 6 (ad vs organic) cannot split the store funnel; only the base (players by join source) and robux_purchase totals split. Fix: a `store_opened` custom event carrying the source (filed as an issue).
- Step 4 by age group is untested (AgeGroupV2 as a funnel filter, Research-Agent tries tomorrow); platform works.
- "Per 100 Tier 2+ players" uses session_start players with tier 2 or higher at join; it misses first-time Tier 2 mid-session, covered by the onboarding tier_2 step for new players.
