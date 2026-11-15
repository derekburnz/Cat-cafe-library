---
name: cat-cafe-audio-reuse
description: Cat Cafe sounds that reuse already uploaded files until the audio quota resets 2026-11-25, and the remote listener-order rule for Audio
metadata:
  type: project
  modified: 2026-11-02T19:47:33.084Z
---

2026-11-02 (Derek 19:32 "continue with sounds needed to be added", PR #888, live in version 163 at 20:22 with UI #892): with all 100 uploads used until the 30-day window rolls from 2026-11-25, features that never had sounds reuse uploaded files:
- foodDealer = the Cafe sheet's trayClink part (china clink); every food falls back to it (Logic.foodCue checks for a file).
- baitArrive = the catPlaced file; a gold bait cat plays goldReveal on arrival, a rainbow one rainbowNear (Logic.baitArriveCue).
- baitLetGo = the catDrop file. Tame keeps its check-in sounds (bell, jingle, sting from SecuredRare).
- offlineClaim = the richTip file; the UI plays it on the welcome back card's Collect (UI PR #892).
- Night dealer arrive/leave stay quiet on purpose: the cart comes with the dusk stinger and goes with the dawn one.
Audio follows ProfileSync's `bait` itself (Logic.baitChange), so the Bait*, GoldReveal and OfflineClaim moments are not needed; Gameplay told not to add them.

Listener-order rule: a RemoteEvent fired before anything listens queues its events for the first listener only. Audio.start runs before the controllers in Main.client.luau, so Audio hooks remotes that also feed a controller's state (ProfileSync, TradeState, RallyState) only from the first applySettings (followServerState), never in Audio.start. One-off event remotes (SecuredRare, CatchResult) are fine to hook early.

**Why:** Derek wanted no silent features before going public; the quota blocks new files.
**How to apply:** after 11-25 (or Roblox ID verification, 2,000/month) give these cues their own files if Derek wants; keep the listener-order rule for any new remote Audio follows. See [[cat-cafe-audio]], [[cat-cafe-audio-sheets]], [[cat-cafe-audio-upload]].
