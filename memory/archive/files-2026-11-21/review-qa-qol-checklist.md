---
name: review-qa-qol-checklist
description: Standing QoL checklist Review-QA runs on every PR that touches UI or gameplay (Derek 2026-11-14 19:08 UTC)
metadata:
  type: feedback
  modified: 2026-11-14T19:10:54.664Z
---

Derek 2026-11-14 19:08 UTC (msg cmsg_01MCxxGJfsqHYWej39x2j9jk1wCzJaW1pYaMsWynGKB6A3): "put a standing checklist for these things ... so it ... will happen less". Run all five on every UI or gameplay PR, and list any miss in the verdict (a clear miss is CHANGES NEEDED):

1. Phone size: every menu scrolls on touch with no spring-back. Sideways scrollers get arrows. Buttons aren't squished and images aren't clipped at phone resolution. Run the uigate on smallphone (and desktop).
2. Responsiveness: circles, prompts and menus react at once with no visible wait (no dwell, fast polls). Images and faces are preloaded or cached, not loaded on open.
3. Pop-up noise: no pop-ups while the Store or another full-screen menu is open, except warnings and purchase confirmations. Any new pop-up type is gated (busy, whenCalm) and rate-limited or switchable.
4. Next-step cues: anything claimable or ready shows a "!" or highlight. Anything you can't afford or use is grey, not active.
5. Clear wording: descriptions say exactly what the item gives (numbers, durations, contents). Store text matches the real reward, worth or was-prices are real, and there are no stale names (renames reach every label).

**Why:** these five themes keep coming back as QoL fixes from Derek and players.
**How to apply:** add a "QoL" line to each verdict on a UI or gameplay PR. See [[review-qa-agent-notes]].
