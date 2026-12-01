---
name: final-update-2026-11-24
description: Derek Nov 24 15:23 UTC ended ads and Home plans; Christmas on Sat Nov 28 12 PM ET is the game's last update; what Growth moved
metadata:
  type: project
---
Derek, Nov 24 15:23 UTC:
- He ended the ads: the game is not recovering on Home.
- Finish all updates.
- Christmas moves to Sat Nov 28 at a good time and is the last update the game gets (the coordinator set it for 12 PM ET, 17:00 UTC).
- Remove the Cherry Blossom event and its code.
- He wanted a final baseline 2 read; it's in Growth-Agent/reads-2026-11-24/final-baseline-2-read.md.
- At 15:24 UTC he dropped the voice work: keep the current voices (Kokoro af_bella).

What Growth did, Nov 24 15:25 to 15:40 UTC:
- **Christmas event card (3056428113926947439):** now starts 2026-11-28 17:00 UTC and ends Jan 3 20:00 UTC, with its description saying Sat Nov 28 12 PM ET.
- **Cherry Blossom card (6693355219203523122):** DELETED 15:31 UTC Nov 24 (Derek: remove the event). DELETE on the same virtual-events URL works.
- **Game description:** the NEXT line now reads Sat Nov 28 at 12 PM ET.
- **API that works:** PATCH apis.roblox.com/virtual-events/v1/virtual-events/<id> with {eventTime:{startTime,endTime}} in ISO with .000Z, or {visibility:'private'}. eventVisibility and startUtc do NOT work. Game description: PATCH develop.roblox.com/v2/places/119569792798199 {description}.
- **Picture swap task:** moved to Sat Nov 28 16:40 UTC (#5698).
- **Turned off:** the Dec 2 Home reads, the Nov 30 go/no-go, the +8 d D7 read and the Plan A read. #5699 closed.
- **Weekend videos (#5697):**
  - Fri 4 PM ET snow_globe teaser ("tomorrow at noon")
  - Sat 12 PM ET launch cut
  - Sun 11 AM ET rainbow_coat
  - cannon_commute dropped

Related: [[christmas-home-set-2026-12-01]], [[story-voice-voicebox-2026-11-24]]

Nov 27 19:33 UTC Derek moved the Christmas launch to SUN Nov 29 12 PM ET (17:00 UTC), 'usage comes back saturday night'. Growth moved: Buffer teaser Sat Nov 28 4 PM ET (end card SUN 12 PM ET), launch cut Sun 12 PM, rainbow coat Mon Nov 30 4 PM ET; event card 3056428113926947439 start 2026-11-29T17:00Z and text (PATCH field is 'description', not displayDescription); game page NEXT line; picture swap task trig_0114vQmsXxy6ChJg1cjUQDKQ to Nov 29 16:40 UTC. Event card picture NOV 29 version handed to Sync.
