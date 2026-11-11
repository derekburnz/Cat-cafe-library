# #1139 Carry every cat: Studio test sheet (QA-Planner, 2026-11-05)

Unblocked: #1138's fix merged (#1373). Run on a local Rojo-built place from latest main, with the Output window open. Related open bug: #1460 (empty arms; a diagnostic with F9 console lines is in #1477).

Result key: PASS / FAIL (screenshot + one line) / N/A.

## 1. Automated pass (one player)
Give the test player each cat in turn as the HeldCat (use a `CatCafeDebug` server command if one exists, or add a test-only one). One row per cat, grouped by breed, then look, then rarity; include outfits and themed cats.

For each cat, check on the client:
- [ ] A: the carried copy has body, head, ears, tail and face and its own look (not a lone Part)
- [ ] B: it sits on the folded arms, within a few studs of the chest, right way up
- [ ] C: the real HeldCat is hidden and only one cat shows
- [ ] D: putting it down shows the cat again, with no leftover copy

| Cat id | Breed / look | Rarity | A | B | C | D | Note |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Log one line per cat (pass or fail and why). Take a screenshot sheet (one image per rarity is enough to start).

## 2. Two players
Player 2 watches Player 1 carry one cat per rarity, plus any with outfits. Same four checks, as seen by Player 2.

| Cat | A | B | C | D |
|---|---|---|---|---|
| | | | | |

## 3. Phone pass
A few cats (small, large, one with an outfit) on a phone device profile.
- [ ] The cat is readable
- [ ] It does not cover the screen
- [ ] Frame rate is OK

## 4. Movement while carrying
- [ ] Walking
- [ ] Jumping
- [ ] Cannon launch while carrying (if allowed)
- [ ] Tackle while carrying
- [ ] Dropping the cat

## Output
QA-Planner writes `docs/playtests/<date>.md` with the per-cat table and the screenshot sheet. One bug ticket per failing cat, or per failing group when they share a cause, linked back to #1139. Fixes: Animation-Engineer (`Effects/Carry.luau`) or Model-Agent (a cat model missing parts or attachments).

Done when every cat passes the carry check, or each failure has its own ticket, and the report is in `docs/playtests/`.
