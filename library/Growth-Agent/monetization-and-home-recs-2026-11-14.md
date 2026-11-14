# Pushing monetization without hurting Home recs (Growth-Agent, 2026-11-14)

Derek 11:39 UTC: "start thinking about how the 2x money badge looks across devices and maybe changing it and occasionally pushing more monetization we have to consider whats needed for home recs".

## What Home ranks on, and where money fits
Derek's list of Home signals (Nov 13): play through rate, first play bounce, play days, playtime, intentional co-play days, qualified sessions, **spend days** and **Robux per user**. Two of the eight are money signals, so selling more helps Home, but only if the other six don't drop. That is a problem when a pop-up makes a new player leave in the first minutes (bounce) or cuts sessions.
Where we stand (last reads): payer conversion is high (1.07% to 1.6%, 92nd to 93rd percentile), but Robux per paying user is low (48, 18th percentile). Many players buy, and they buy cheap. 2x Money at R$5 is two thirds of pass sales and brings about 3 Robux each.
**So the job is to raise the amount per buyer and the number of days people buy, not to add more pop-ups.**

## The plan, in order
1. **Price ladder (no new UI, biggest win).** 2x Money 5 to 25, 3x 15 to 59, 4x 25 to 99, then managed pricing on. This is already proposed (key-stats-private/store-prices-2026-11-13.md) and Derek sets prices. Gentler floor: 15, 39, 69. Check after 3 days: money pass Robux per day beats the old 3 days, and 2x sales don't fall more than 80%.
2. **Today's Deal (spend days).** One R$25 fixed deal a day, from Tier 2 up, once per player per day, no countdown. Spec is done (Design-Agent/notes/todays-deal-3996.md, #3996). It gives payers a reason to buy on a second and third day, which is exactly what "spend days" counts.
3. **Update day offers (occasional push, about once a week).** On a big update day (like the Sat packs and Sun Rift Run), the update's own item goes first on Featured with a plain line ("New today"). A real sale may carry its real end date ("Sale ends Sunday"). No fake timers or "only X left". One per week at most, so it stays special.
4. **One moment offer, at the right moment.** After a player's first rank up (Tier 2) or a first Rare-or-better catch, show the one item that fits that moment once: Second Bait Bowl after rank up, Lucky Charm after a rare. It's a small card with a clear X. Never in the first 15 minutes of an account (quiet start), never twice in a session, and a decline is kept for the session.
5. **2x Money badge (Design-Agent is reviewing the look).** Placement needs from growth:
   - It stays quiet ("x2", no price) for the first 30 minutes, as now.
   - It must never cover or push the money and fish counters, on any device. On a phone it is one compact pill to the right of the counters, at the same height. It should be big enough to tap (44 px) but no taller than the counters.
   - After the quiet window: "X2 Cash" plus the price on one line, with one tap to buy (as now).
   - Once owned, it shows 2x, 3x or 4x in gold and stays.
   - If the price changes, the price line follows the store price automatically (it already reads it).
   - Track a tap on the badge (store funnel source "hud_badge") so we can see how many buys it brings per device.

## Guardrails (what makes us roll a push back)
Compare each push against the 3 days before it, by device. **Ignore day 7 numbers for now (Derek).**
- 5 minute share of new players down more than 3 points, or first play bounce up more than 3 points.
- Average session down more than 5%.
- Day 1 return down more than 1 point.
- If any of these trips, turn the push off (they are all behind switches) and read again the next day.

## Policy check (monetization-policy skill)
- Today's Deal, update offers and moment offers are all fixed contents, so there are no paid random items. Anything with a random part (trait rolls, crates) keeps its odds on the purchase screen, and PolicyService-restricted players get the fixed fallback.
- No dark patterns for a young audience: no fake timers, no "only X left", no "your friend bought", no nagging after a decline, and prices are shown in Robux before confirm.
- Coins stay unbuyable.

## How we read it
Each Monday: spend days per payer, Robux per paying user, payer conversion, and the guardrails above, split at each push's start time. Funnel source on every Store open (badge, deal card, moment offer, Featured) so we know which push sold what.

## Derek answers (11:50 UTC Nov 14) and status
- 1 price ladder: OK, live 11:53 UTC at 2x 25, 3x 59, 4x 99 (were 15, 39, 69). Managed pricing off.
- 2 Today's Deal: OK (#3996, Gameplay-Engineer).
- 3 Update day offer: OK (#4175).
- 4 changed: Starter Bundle suggestion on screen after 10 to 15 min instead of the moment offer (#4174). Derek asked for a small X after 3 to 5 s; that fails the policy, so the issue uses a normal X at once plus auto close after 6 s (sent to the coordinator).
- Badge: built in #4173 (Design-Agent): "2x Money", live price, no gold owned state. Purchase source for badge buys: #4176.
