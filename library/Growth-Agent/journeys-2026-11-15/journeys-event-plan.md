# Roblox Journeys: event plan for non-linear stats (Growth-Agent, 2026-11-15, for Derek's 16:23 UTC ask)

Source: Roblox docs "Journey events" (create.roblox.com/docs/production/analytics/journey-events). The Journeys page exists in Creator Hub (Analytics > Journeys, Beta), nothing is configured yet.

## What a Journey is
A journey has 2 to 10 stages; each stage holds 1 to 10 nodes (alternatives that count as equal progress). Roblox adds stage 0 "__entry__" itself. The server logs one node with `AnalyticsService:LogJourneyEvent(player, journeyName, nodeName, sessionId?, field1?, field2?, field3?)` (up to 3 custom fields). Progress only moves forward; skipping a stage counts the middle stages as skipped. For repeatable flows (opening the Store many times) pass a GUID session id per attempt. The page shows a Sankey of paths, drop-offs by node, and filters by custom field 1 to 3, device, payer, new user, age. Config is stored as a Creator Config of type JourneysConfig, so it can be created through Open Cloud with an API key that has universe:write, or by hand in Creator Hub (Create > stages and nodes > Add to code).
Limits that shape the plan: node names are fixed in the config (no per-item nodes for 60 store items), so items go in custom fields 1 to 3 and are filtered or split on the page. A config change makes a new version; players keep the version they entered on.

## What we log already (so we only add the gaps)
trade_done (cats moved, rarity, no item types), store_opened (source, tier, device), store_tab, store_buy (sku), store_cancelled (sku), purchase_source (sku, source, device), event_rsvp (the ask: shown, remind, later, going, none, failed). robux_purchase undercounts (#4442 race and website buys), so item bought must come from the server receipt path, not that event.

## Journeys to build (4)
1. StoreVisit (session id per Store open): stage 1 opened (nodes OpenedFromHud, OpenedFromSign, OpenedFromPrompt, OpenedOther; field 1 = join source tier text); stage 2 browsed (nodes ViewedTab, TappedInfo; field 1 = tab, field 2 = item id); stage 3 pressed buy (node PressedBuy; field 2 = sku); stage 4 end (nodes Bought, Cancelled, LeftWithoutBuying; field 2 = sku). Answers: clicked Store, clicked detail on which item, bought which item.
2. Trade (session id per trade): stage 1 trade started (OpenedTrade); stage 2 offered (AddedCat, AddedDecor, AddedOther; field 1 = item type); stage 3 confirmed (BothAccepted); stage 4 done (TradeDone, TradeCancelled; field 1 = item type mix, field 2 = rarity band, never who). Answers: trades completed, which item types.
3. EventAsk (one per event, journey name per update event so versions do not mix, session id per sign or ask): stage 1 saw it (SawSign, SawAsk); stage 2 acted (PressedInterested, PressedRemind, PressedLater, Closed); stage 3 confirmed (RobloxGoing, RobloxNotGoing, Failed). Answers: clicked Interested on the sign. Keep event_rsvp as is.
4. FirstTenMinutes (one per player session, session id = join id, new players only via field 3 = new): stage 1 first act (nodes Bowl, Cannon, Rescue, Store, Menu, Idle); stage 2 second act (same set plus Trade, Quest); stage 3 third act; stage 4 end (nodes Rank2, StillPlaying10Min, Left). Answers: what do new players do in what order, which path keeps them (the non-linear view the onboarding funnel cannot give).
5. AreaVisit (session id per cannon trip): stage 1 opened Cannon (field 1 = tier); stage 2 picked (nodes Alley, Park, Neighbourhood, Woods, Sewer, Desert, Ruins, Snowy, WaterPark, Castle, Locked); stage 3 arrived or turned back (Arrived, TurnedBack); stage 4 first catch there (Caught, LeftNoCatch). Answers: which areas players pick, how many hit a locked area, and where trips die.
6. PassOffer (per card view): stage 1 saw it (nodes MoneyCard, VipCard, AutoBowlCard, StarterBundle, OutfitPack, TodaysDeal; field 1 = where it showed); stage 2 engaged (TappedInfo, PressedBuy, Closed); stage 3 result (Bought, Cancelled, Ignored). Answers: which offer gets looked at, which converts, and the Money card redesign before and after.
7. Quit moment (one per leave): stage 1 last screen (nodes Hud, Store, Cannon, Trade, Menu, Event, Tutorial); stage 2 state (HadMoney, NoMoney, NeedKinds, NeedCoins, Ready); stage 3 left. Field 1 = tier. Complements quit_have. Answers: where and with what in hand players leave.
8. ReturnPath (returning players, first 5 minutes of a later session): stage 1 first act (Collected, Gift, Event, Store, Cannon, Trade); stage 2 second act; stage 3 stayed 5 min or left. Answers: what brings players back and what they do first (D1 and D7 levers).
9. Mystic Pool and Ticket Booth path (per use): stage 1 opened; stage 2 option (field 1 = token or prize type); stage 3 spent or left; stage 4 outcome (Won, Nothing, Cancelled). Behind each feature's own switch. Answers: whether these extras get used and by whom.
10. Later: Codes redeemed path, Today's Deal, daily prizes.
Journey count limit to check on the page (about 10); items 4 to 9 are ranked by value: FirstTenMinutes, AreaVisit, PassOffer first, the rest after the first read.

## Cost and rules
- Server calls only, validated at the same spots the existing Telemetry events fire (StoreFunnel, TradeService, the RSVP handler). About 3 to 6 lines per spot. One new module `Journeys.luau` with the journey and node names as constants so a typo cannot silently drop events.
- No user ids, names or text in fields. Item ids and tiers only.
- The journey and node names must match the published config exactly, so publish the config first, then ship the code.
- Behind a switch so it can be turned off; no restart needed.
- NOT on the tonight freeze path. Build after the 22:00 UTC window; first read tomorrow's data after Roblox's daily config processing.

## Plan
1. Growth-Agent: create the 3 configs in Creator Hub (or Open Cloud with the existing key if it has universe:write) after Derek's OK.
2. Gameplay-Engineer: Journeys.luau and the call sites behind a switch (issue filed).
3. Review-QA: playtest in Studio that each node fires once with the right fields.
4. Growth-Agent: first read about two days after it goes live.
