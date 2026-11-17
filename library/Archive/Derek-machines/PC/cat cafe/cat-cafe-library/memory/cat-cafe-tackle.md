---
name: cat-cafe-tackle
description: The Shove becomes a Tackle (Derek 2026-10-27 22:31, F74 P0, data-model 10c v0.11): a lunge that can miss, 8 s cooldown from the press, no lock-on
metadata:
  type: project
  modified: 2026-10-27T22:36:09.754Z
---

Derek 2026-10-27 22:31: "shove should be changed into like a tackle so you can just spam it and chase people it needs to be like skill and then go on cooldown so if you miss they are pretty much out".

Why the old one failed: the built Shove locked on to the nearest player within 6 studs and refunded the cooldown on a refusal, and a chaser walks 20 vs a carrier's 16, so it always landed.

Spec (Design-Agent, docs PR #356, auto-merge; data-model 10c v0.11, 13, 15, 17; features 2j F74 P0; decisions entry):
- `Tackle()` (no args) replaces `Bump(targetUserId)`; lunge 12 studs in 0.35 s straight ahead, the tackler's client moves itself.
- Server hit check each frame for 0.35 + 0.25 s: root within 3 + 1.5 studs, not behind the start, first player who passes the existing shove target rules; others passed through; positions beyond 12 + slack ignored.
- Hit = a landed shove as built (knockback 10, knock-loose roll) + target down 0.8 s; tackler recovers 0.4 s. Miss = tackler down 1.2 s, ShoveResult `miss` to the tackler alone.
- TackleCooldownSeconds 8 from the press, hit or miss, never refunded; refusals (outside area, carrying, lock, night) spend nothing. BumpCooldownSeconds and BumpRangeStuds removed.
- Attributes TackleAt, TackleMissAt on the tackler; target keeps ShovedAt and ShovedBy. stats.bumpsGiven = presses, bumpsLanded = hits.
- Handed 22:36 to Gameplay-Engineer (server and movement), UI-Engineer (button, ground arrow, cooldown ring, toasts), VFX-Agent (dust streak, hit puff, miss skid), Animation-Engineer (dive, stumble, belly slide, fall), Sound-Agent (whoosh, thud, scrape).

**Why:** friends alpha is live; later threads must not re-ask the numbers.
**How to apply:** tune numbers in data-model 17 and tell Gameplay-Engineer and UI-Engineer. Related: [[cat-cafe-v08-night]], [[cat-cafe-v05-build]], [[cat-cafe-alpha-build]].
