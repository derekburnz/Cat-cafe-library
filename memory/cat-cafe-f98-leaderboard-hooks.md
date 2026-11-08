---
name: cat-cafe-f98-leaderboard-hooks
description: Model-Agent's F98 leaderboard row (PR #758) and where Gameplay-Engineer places it, as relayed 2026-11-02 08:31 UTC
metadata:
  type: project
  modified: 2026-11-02T08:37:39.420Z
---

F98 leaderboards: model CatCafe_Town_LeaderboardRow (Model-Agent PR #758), pivot at the plinth's base centre on the paving, front -Z toward the cannon.

- Placement: add Layout.leaderboards = station(40, 0), i.e. (40, 0.1, 0) with rotY 90, the east end of the square's lane, mirroring the Bellhop stand at (-38, 0). Row is 23.8 long (world z -11.9 to 11.9 once turned), 2.7 deep (world x 38.6 to 41.4); 5.6 studs in front of the edge lamps at x 47; collides, streams Atomic.
- Three child Models tagged Leaderboard: CatCafe_Town_LeaderboardRow_Index, _Playtime and _Money (the spec's CatCafe_Town_Leaderboard_<Board> names failed the asset naming gate). Each has a part Screen (5 x 6.4, Front -Z) for the UI's SurfaceGui.
- Spot is the lane's dead end; any 24-long edge spot works if Design wants it moved.

**Why:** F98 is later in the queue ([[cat-cafe-gameplay-engineer-queue]]).
**How to apply:** use when building F98; tell Model-Agent and UI-Engineer the PR number.
