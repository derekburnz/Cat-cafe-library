# Tablet gap reads for #5686 (Nov 23 17:30 UTC)

The window is 17:00 UTC Nov 22 to 17:00 UTC Nov 23, all players, from Creator Hub CustomEventCount.
- **Home rec split:** not possible. Custom events and funnels can't be split by acquisition source.
- **FPS values:** not readable. The gateway has no value-sum metric for custom events; only counts by field come through. To read fps, GE would need to put an fps bucket in a field, for example field 3 "q0:fps30-45". Until then:
  - the marks reached show who is still playing;
  - the quality field shows the graphics level.

## 1. client_fps marks reached (sessions), share of m1
| Device | m1 | m3 | m10 | m10 / m1 |
|---|---|---|---|---|
| Phone | 90 | 70 | 46 | 51% |
| Tablet | 81 | 62 | 28 | **35%** |
| Computer | 51 | 54 | 28 | 55% |
| Console | 19 | 21 | 12 | 63% |

Tablets keep up to minute 3, then fall off between 3 and 10 min. On graphics quality, most tablets run "low" at q0:
- tablet 101 of 171 samples;
- phone 137 of 206;
- computers are "std".

## 2. client_load, first join, seconds
| Device | under 3 s | 3 to 6 | 6 to 10 | 10 to 20 | 20+ |
|---|---|---|---|---|---|
| Phone (121) | 48% | 14% | 9% | 21% | 7% |
| Tablet (124) | **71%** | 11% | 6% | 11% | 2% |
| Computer (62) | 61% | 13% | 11% | 13% | 3% |
| Console (21) | 57% | 10% | 0% | 19% | 14% |

Tablets load the fastest, so loading is not the gap.

## 3. session_end (field 2 tier, field 1 minutes, field 3 device)
| Device | Ends at Tier 1 | Tier 2 | Tier 3 | Tier 4+ | Session 6+ min |
|---|---|---|---|---|---|
| Phone (146) | 25% | 19% | 10% | 46% | 39% |
| Tablet (131) | 21% | **31%** | 8% | 40% | 29% |
| Computer (82) | 13% | 26% | 4% | 57% | 44% |
| Console (31) | 10% | 32% | 13% | 45% | 45% |

The 1_funded share is part of Tier 1: phone 6, tablet 5.

tier3_trip "left_*" has only 8 events in the window (left_cannon_open 5, left_none 3). That is too few to split by device.

## Read
- Tablet players load fast and play past minute 3 like phones.
- Then more of them stop at Tier 2. 31% of tablet sessions end there, against 19% on phones.
- Fewer tablet sessions last 6+ minutes: 29% against 39% on phones.
- So the drop is the Tier 2 stretch (Park trip and Park catch) between minutes 3 and 10, not loading. Frame rate can't be ruled in or out without an fps bucket in a field.
