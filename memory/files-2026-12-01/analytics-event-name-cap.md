---
name: analytics-event-name-cap
description: 49 of 254 custom event names log nothing on live; the 100 name cap was ruled out (205 record), cause still open
metadata:
  type: project
  modified: 2026-11-22T20:39:13.046Z
---

Nov 22 2026: Growth checked all 254 Telemetry CustomEvent names in Creator Hub (CustomEventCountUser per UTC day, Nov 1 to 22). 205 have data and 49 have none, so the all-time "100 custom events" cap in the Roblox docs is NOT what hides them (GE's earlier guess was wrong). List: library or project file Growth-Agent/reads-2026-11-22/custom-event-names-with-data.md.

Dark but should fire: rank_ready_left, tier3_left, picnic_cat_caught, picnic_ring_empty, start_cannon, rank_up_spotlight_closed, quick_return, days_played, return_card, session_feedback_ctx, and the buys (paid_item, purchase_source, gift_buy...).

Clues: paid_item goes out one line after robux_purchase with identical value and fields, and session_feedback_ctx between session_feedback and session_feedback_where. One records and its twin does not, so it is the name (or the days of data), not fields, EventGate or call path. Growth's per-day reads: distinct names with data sat at a hard 99 Nov 10 to 13, then 131 to 156 from Nov 14 (no flat cap now); robux_purchase has data only Nov 8, session_feedback only Nov 15, picnic_cat_caught and start_cannon never. Sync's Studio D:Invoke("telemetry", 300) is pending to prove the code sends them.

**How to apply:** until solved, put new logging under a name that already records (its 3 fields carry the detail). #5672 eventFold (shared/EventFold) folds 9 more (picnic_cat_caught, start_cannon, hood_welcome, days_played, return_card, quick_return, rank_up_spotlight_closed, snowglobe_catch, gift_buy) into picnic_started, free_start, tier3_trip, daily_gift, rank_up_spotlight_shown and camp_extra, old name in field 1. #5668 leaveLogFold does the same for tier3_left (to tier3_trip "left_<furthest>") and rank_ready_left (to session_end tier "1_funded"/"1_short"). Related: [[gameplay-engineer-2026-11-22]].
