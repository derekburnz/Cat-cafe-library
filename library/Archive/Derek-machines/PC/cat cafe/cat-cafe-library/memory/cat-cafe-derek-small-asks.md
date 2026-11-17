---
name: cat-cafe-derek-small-asks
description: Derek's small gameplay asks from 2026-10-28 to 10-30 (relayed 11-01) still queued for Gameplay-Engineer after the feature specs
metadata:
  type: project
  modified: 2026-11-01T23:36:21.020Z
---

As of 2026-11-02 19:50 every item here is DONE or another thread's; nothing left for Gameplay-Engineer.
- Quest and achievement claims lag; Claim All. DONE #818 (11-02).
- Decor from crates only: DONE by F97 section 2 (notes-10-28-to-10-30.md). Decor store floating models bug: art side (Model-Agent).
- Tips collected automatically except rich customers and trades: DONE by F97 section 1.
- Cats sleep on the floor: default beds in corners and sides. DONE #831 (2f9c4271, 11-02).
- Carry animation plays but the cat is missing from the arms: Animation-Engineer's #807 (1a94d33b) reworked the carried cat across the arms; treat as done unless Derek sees it again.
- Walking through closed doors at night; the door should open for its owner. DONE #824 (11-02).
- Equip Best for decor (highest rarity): DONE #828 (2249a5ba, 11-02); UI-Engineer adds the button. Camera zoom-out cap: DONE #878 (60 studs, Derek's card 11-02 18:40, live v158).
- Manage the food bowl, tame or let go, from anywhere: DONE #720 (v109).
- Reset character (wipe save) option for testing: DONE #842 (2e54e014) with UI row #846.
- Longer speed boost after a catch (bigger maps): DONE #836 CatchRushSeconds 10 (11-02). Some cats miss the gem on top: Model-Agent's.
- Epic and better almost never from the wild: DONE by F97 section 7 (WaveMinRareRerollOdds).
- Cats roam the cafe instead of waddling in place: DONE by Animation-Engineer (Effects/CafeWalk, effects-list line 159). Tutorial quests reworked: covered by F87 goal card and intro v3 (F97 section 8).
- Restart warnings: subscribe MessagingService topic CatCafeAnnounce, JSON {kind="restart", seconds 0..600}, toast all (sender live #613). Receiver DONE #821 (11-02).
- BugReportService saves filteredText (TextService:FilterStringAsync broadcast) before release: DONE #839 (16827ebf); Tools-Agent #840 changes bug-reports.sh.
- Night lights too bright: DONE #838 (11-02) (Model-Agent numbers: Neon 220,165,110, panes 0.55, PointLight 0.5/8, street SpotLight 1.5/24, lower night Ambient and Bloom).

**Why:** Derek asked for these; they were relayed late and must not be lost.
**How to apply:** after the feature queue in [[cat-cafe-gameplay-engineer-queue]].
