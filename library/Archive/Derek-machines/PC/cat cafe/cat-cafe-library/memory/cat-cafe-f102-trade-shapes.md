---
name: cat-cafe-f102-trade-shapes
description: F102 trading payload shapes Gameplay-Engineer promised UI-Engineer on 2026-11-02 12:58 (TradeService must match them)
metadata:
  type: project
  modified: 2026-11-02T12:58:14.042Z
---

Spec: docs/design/cat-cafe/trading.md (remotes, saves, Config, safety path). UI-Engineer builds the trade UI against these shapes before TradeService exists; Gameplay-Engineer must build to them (or tell UI-Engineer of any change).

UI events map 1:1 to remotes: requestTrade(userId) TradeRequest, respondTrade(requestId, accept) TradeRespond, tradeOffer(tradeId, "add"|"remove", uid) TradeOffer, tradeReady(tradeId, version, ready) TradeReady, tradeConfirm(tradeId, version) TradeConfirm, tradeCancel(tradeId) TradeCancel, setTradeRequests(mode) through SetSetting settings.tradeRequests. Hooks UI.trade.asked/state/done/ended.

Server to client:
- TradeAsked(requestId, fromUserId, fromName, expiresAt) with expiresAt in Workspace:GetServerTimeNow() time.
- TradeState(state?) nil closes: { tradeId, version, phase "offer"|"countdown"|"confirm", countdownEndsAt? (server time), me: TradeSide, them: TradeSide, changed? { side "me"|"them", uid, at }, giveValue, getValue (Collector values), lopsided, gift, myRateNow, theirRateForMe }.
- TradeSide { userId, name (display name), ready, confirmed, cats: { TradeTile } }; TradeTile { uid, catId, rarity, variant "gold"|"rainbow"|nil, level, charm?, rateForMe }.
- TradeDone(tradeId, gave: {CatSummary}, got: {CatSummary}); CatSummary { catId, rarity, variant?, level }.
- TradeEnded(tradeId, reason) with display words ("Sam left", "Trade cancelled", "Out of the safe zone").
- tradeLog rides in ProfileSync.
- UI-Engineer 13:05 asks, agreed: Player attribute Tier (cafe tier), Player attribute Trading (true while in a trade), Workspace attributes TradeMinTier (live minimum, Debug tradeMinTier changes it) and TradingOn (false when CatCafe_Flags.trading is off). Refusals are server toasts. Trade button in the top right row next to Invite.
- UI-Engineer 13:51 (UI part 1 #834), agreed: the Trade requests setting rides the existing SetSetting(key, value) as "tradeRequests" with "everyone" | "friends" | "off"; ProfileSync carries settings.tradeRequests and tradeLog (up to 20 { id, at, partnerName, gave, got }).

**Why:** a promise to another thread; a new Gameplay-Engineer would not see the relay.
**How to apply:** put these in shared/Types with F102; queue [[cat-cafe-gameplay-engineer-queue]], contracts [[cat-cafe-engineer-contracts]].
- As built in #854: TradeState also carries confirmAt (server time) on phase "confirm" only when that side must wait (lopsided or gift warning, TradeConfirmWaitSeconds); server phase "committing" is shown as "confirm". Kill switch DataStore CatCafe_Flags keys "trading" (bool) and "tradeMinTier" (number), read every TradeFlagCheckSeconds; Studio uses _dev stores, memory without API access. Settings key tradeRequests ("everyone" default, "friends", "off") lands after UI #848.
