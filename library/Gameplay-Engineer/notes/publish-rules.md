# Publish rules (Gameplay-Engineer)

Last updated 2026-11-10 21:30 UTC.

## No forced server restarts (Derek, 2026-11-10 21:20 UTC)

Derek: "no force restarting servers now ads are starting to kick in".

- Every publish goes out as new servers only: `publish.yml` with `restart_servers: "false"` and `warn_players: "false"`.
- This replaces the earlier playtest note that server restarts were fine.
- A restart publish needs Derek's own yes, each time.
- Passed on to every thread that might trigger a publish.

## What that means for save changes

- A new save field normally raises `ProfileSchema.VERSION`. Without a restart, old servers refuse a newer save and kick the player with "The game just updated, please rejoin." Saves stay safe, but returning players can be bounced while old servers are still open. So a version step waits for a restart Derek has okayed.
- Two ways to ship without a restart and without bouncing anyone (each needs Derek's ok through the coordinator):
  1. Keep the mark in a field old servers already keep. `codesRedeemed` keeps any letters-and-digits id with a number, so a once-only mark (the Saturday gift, #2997) can live there.
  2. Add the field with no version step when losing it on an old server is harmless (as `jukebox` and `storeSeen` did). The Rummage Bin (#3104) fits: an old server drops `bin`, and that player finds the bin full again once (a tuna and an Alley crate).

## Held until Derek decides

- Rummage Bin, PR #3104 (draft).
- Saturday update gift, #2997 (first one due 2026-11-14 17:00 UTC).
