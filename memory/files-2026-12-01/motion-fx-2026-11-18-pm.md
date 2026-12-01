---
name: motion-fx-2026-11-18-pm
description: Motion-FX Nov 18 pm: phone vibration removed #5215, shield chip over Cannon/Cafe #5234, nightBright #5242 (on 14:45 UTC), ringSolid #5259
metadata:
  type: project
  modified: 2026-11-18T14:45:38.536Z
---

Derek asks Nov 18, all handled by Motion-FX (see [[gems-in-view-5201]] for the morning one):
- 13:03 "remove phone vibrate": #5214/#5215 merged 13:37 UTC. Phone HapticEffect taps removed from Effects/Rumble; gamepad rumble stays. No switch.
- 13:29 safe shield chip "above the cannon/cafe buttons": #5233/#5234 merged 14:39 UTC. Chip lives in its own ScreenGui CatCafeSafe, placed at HUD.shieldTop(); HUD.setShieldSlot keeps a slot so Drop/tutorial strip stack above it. UI gate scenes TackleShield/PackDropShield read CatCafeSafe. No switch.
- 14:07 "night slightly too dark": #5240/#5242 merged 14:43 UTC, switch nightBright set true 14:45 UTC (flags run 44327677019). DayLight.BRIGHT_NIGHT: Brightness 0.85, OutdoorAmbient 72,80,135, Ambient 34,38,60, exposure 0.15. Sync PASS (Alleyway, Snowy).
- 14:40 ring gap on double/paw catch rings: #5256/#5259, switch ringSolid (off by default). Cause: #4842 dark rim on the target ring, hidden only on plain rings. Turn ringSolid on after merge and Sync's daylight look (rim was for contrast on light floors).

LiveFlags count after nightBright and ringSolid: 62. GE train #5257 races it.

**How to apply:** if night is called too bright or dark again, tune DayLight.BRIGHT_NIGHT, not NIGHT.
