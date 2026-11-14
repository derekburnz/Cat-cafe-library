# Sunday 3 New Worlds: in-game announcement and restart banner copy

Restart Sunday Nov 15 20:00 UTC (3 PM ET), followed by ADMIN EVENTS (Admin Wheel, 2x money, cat showers). Public-safe: no Secret names or looks, never "free" for fish or store items, no countdown pressure beyond the real restart, no "last chance".
Fits RestartNotice.text's shape (same lead-in and "your cafe is saved" ending as #4198), so GE can drop the line straight into the Sunday entry.

## Restart warning (RestartNotice, Sunday window only)
- Promise line (replaces "then a 30-minute event!"): `then 3 NEW WORLDS and ADMIN EVENTS!`
- After-zero phrase: `3 NEW WORLDS and ADMIN EVENTS!`

Which gives:
- 600 s: `A quick update is coming in 10 minutes, then 3 NEW WORLDS and ADMIN EVENTS! Keep playing, your cafe is saved.`
- 120 s: `A quick update is coming in 2 minutes, then 3 NEW WORLDS and ADMIN EVENTS! Keep playing, your cafe is saved.`
- 60 s: `A quick update is coming in 1 minute, then 3 NEW WORLDS and ADMIN EVENTS! Keep playing, your cafe is saved.`
- 30 s: `Quick update in 30 seconds, then 3 NEW WORLDS and ADMIN EVENTS! Your cafe is saved.`
- 0 s: `Updating now. Join again for 3 NEW WORLDS and ADMIN EVENTS! Your cafe is saved.`

## Lead-up shouts (optional, /shout, before the restart)
- 19:30 UTC: `3 NEW WORLDS arrive in 30 minutes: Snowy Mountain, Water Park and Medieval Castle!`
- 19:50 UTC: `Update in 10 minutes! Stay for ADMIN EVENTS right after: the Admin Wheel, 2x money and cat showers!`

## After servers are back (join toast or /shout, once at about +1 min)
`Welcome to the new update! 3 NEW WORLDS are open: Snowy Mountain (Tier 8), Water Park (Tier 9) and Medieval Castle (Tier 10). ADMIN EVENTS start now!`
Short version for a phone toast: `3 NEW WORLDS are open! ADMIN EVENTS start now!`

## During the hour (/shout, one every 10 to 15 min, no more)
- `The Admin Wheel is spinning! Everyone online gets a spin.` (only if every player online gets one; otherwise `The Admin Wheel is out! Watch for your spin.`)
- `2x money for the next %d minutes. Enjoy!`
- `Cat shower incoming! Look up!`
- `Tiers 2 to 7 are easier to reach now. The new worlds open at Tiers 8, 9 and 10.`
- `New: Rift Run and the Golden Fish Store. Check them out!`
- Station lines: `Snowy Mountain: build the Cat Fusion Observatory!` / `Water Park: win prizes at the Ticket Booth!` / `Medieval Castle: raise a baby dragon at the Dragon Keep!`

## End of the hour
`ADMIN EVENTS are over. Thanks for playing! Your new worlds are here to stay.`

## What's new board (2 lines)
- `3 NEW WORLDS: Snowy Mountain, Water Park and Medieval Castle, with 30 new cats.`
- `Tiers 2 to 7 are now much easier to reach.`

## What's new rows for the Sunday refresh (#2718, max 28 characters, merge only once each thing is live)
| id | icon | text | chars | when |
|---|---|---|---:|---|
| tiers_easier | faster | Tiers 2 to 7 easier to reach | 28 | once #4199 is live |
| snowy_mountain | new | Snowy Mountain opens (T8) | 25 | Sunday areas switch |
| water_park | new | Water Park opens (Tier 9) | 25 | Sunday areas switch |
| medieval_castle | new | Medieval Castle opens (T10) | 27 | Sunday areas switch |
| new_cats_30 | cat | 30 new cats to catch | 20 | Sunday areas switch |
| fusion_obs | new | Cat Fusion Observatory | 22 | station switch |
| ticket_booth | new | Ticket Booth prizes | 19 | station switch |
| dragon_keep | new | Raise a dragon: Dragon Keep | 27 | station switch |
| rift_run | new | Rift Run arcade game | 20 | rift switch |
| fish_store | new | Golden Fish Store | 17 | store toggle |
Research-Agent opens the WhatsNew PR right after the Sunday switches go on (one PR, newest first).

## Tease the next event (Derek 15:12 UTC: every event points to the next one)
Next after Sunday: 10 SECRET CATS, Sat Nov 21, 3 PM ET (secrets-update-event-plan.md). Only shapes and "10 Secret cats", never names or looks.
- End shout (replaces the plain end line): `ADMIN EVENTS are over, thanks for playing! Next Saturday at 3 PM ET: 10 SECRET CATS. Tap Notify Me on our event!`
- Mid-hour shout (once, about 20:40): `Coming next Saturday: 10 Secret cats, one in every area. Stay tuned!`
- Sunday event card, last line: `Next week: 10 SECRET CATS, Sat Nov 21 at 3 PM ET.`
- Game description NEXT line after Sunday: `NEXT: 10 SECRET CATS + ADMIN EVENTS Sat Nov 21, 3 PM ET`
- In-game "Next event" strip or toast (Design-Agent): `Next event: 10 SECRET CATS, Sat 3 PM ET` with the event's Notify Me link via the existing events entry, shown after the party ends and on join until the event starts. Local-time display if the strip already supports it.
- Roblox event for the Secrets made on Sunday right after the 3 New Worlds one ends, so Notify Me works the whole week.
Honest and calm: no countdown pressure, no "last chance", no rewards for tapping Notify Me.
