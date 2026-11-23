---
name: analytics-custom-event-cap
description: No hard 100 custom event name cap in practice (145 names logged Nov 13-14); robux_purchase empty because of the pass race #4442 and website buys (#4438)
metadata:
  type: project
---

2026-11-15, Growth-Agent (#4438). Roblox docs say "up to 100 custom events", but the analytics read for Nov 13 to 14 returned data for 145 distinct names, so the cap is not what drops events. Do not blame it again.

robux_purchase returned no data on Nov 13 or 14, against about 38 group sales. The causes are Gameplay-Engineer's pass purchase race (#4442) and passes bought on the website, which never reach a server. client_boot and pal_join also had no data.

Name lists: Growth-Agent/telemetry-2026-11-15/ (with data, and in code but no data).

**How to apply:** count real sales from the group Sale transactions. From Nov 17, compare robux_purchase with sales made in the game only.
