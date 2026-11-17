# Design-Agent handoff (2026-11-11, 17:15 UTC)

Lane: game-designer for Catch a Cat Cafe (friend's project, Derek2). Specs live in `docs/design/cat-cafe/`; decisions are appended to `docs/decisions.md` (append only). Branches are `friend/<topic>`. Every PR is reviewed by Review-Agent, then marked ready and auto-merged (MERGE).

## PRs in flight (all reviewed, auto-merge on)
| PR | What | State at handoff |
|---|---|---|
| #3264 | Trait station spec, now the **Mystic Pool** (`trait-station.md`) | CI running after a main merge |
| #3318 | Circle Streak: first game each UTC day is free (closes part of #3296) | MERGED 17:16 UTC |
| #3336 | Rank #1/#2/#3 chat titles (closes #3333) | CI running |

Merged today: #3262 (economy ladder v8), #3300 (Mouse Dash and Lucky Charm specs), #3334 (Owner tag and Met the Owner badge, closes #3324), #3279 and #3291 (title chat colour, Bag Titles tab).

**If one goes red or dirty:**
- decisions.md conflicts: merge origin/main and keep both sides, main's first.
- The UI gate "TipJar tap 34 px" failure was main's and was fixed by #3319.

## Mystic Pool (#3196, #3314; spec in `trait-station.md` on #3264)
- **Approved by Derek2** 2026-11-11 ("Yes for everything").
- **The station:**
  - The Park's Picnic Basket becomes the **Mystic Pool**.
  - **Sage Sorrel**, a wizard cat, drops your cat into a glowing pool.
- **The animation:**
  - The pool steps up the colours: grey, green, blue, gold, then mythic purple with a rainbow shimmer and a star burst. It stops on the server's rarity, about 0.6 s per step.
  - The cat pops out and the trait card rises.
  - Tap to skip, from the first roll.
  - The button reads "Roll again". There is no near-miss teasing.
- **Rarity odds:** Common 55%, Uncommon 28%, Rare 12%, Legendary 4%, Mythic 1%.
- **Traits:**
  - Common to Rare: 6 single traits (Big Tipper, Night Owl, Fast Learner, Lucky Bowl, Quick Paws, Rich Friend), each stronger at each rarity.
  - Legendary (two effects): Golden Whiskers, Moonlit Hunter, Prodigy, Lightning Tail.
  - Mythic (three effects): Cosmic Fortune, Eternal Night, Star Sage.
- **Caps** (§2d):
  - bowl luck: best 3 working cats, at most +36%, inside LuckMax;
  - speed: best 1 cat, at most +1.5;
  - rich rate: best 2 cats, at most +24%, under Cafe Style's paid 0.25.
- **Cost and rolls:**
  - 10 golden fish or 1 Trait Token per roll.
  - Keep-or-swap after every roll.
  - **5 free starter rolls**, saved as `traitFreeRollsUsed` counting up from 0 and never defaulted to 5.
- **Save and publish:**
  - The save changes need a save version step and **one restart publish**. Ask Derek's yes at that time.
  - Build behind LiveFlag `traits`, off.
- **Before the flag goes on:**
  - Gameplay must add a Pace profile "every pass + traits" and show Tier 2 still takes at least 5 min and Tier 5 at least 1 h.
  - Monetization's stacking sheet already passes.
- **Who does what:**
  - Gameplay-Engineer was told to build it.
  - Model lane: Sorrel and the pool. Animation/VFX lane: the pool animation. Derek hadn't named who does models.
  - Concept pictures: `/mnt/project-files/Design-Agent/images/mystic-pool-concept.png` and `mystic-pool-colour-steps.png`.

## Mouse Dash: PAUSED by Derek (2026-11-11 14:51)
- The spec is in `new-activities.md` §4 (merged in #3300). It's a second Arcade game: a 6-hole whack-a-mouse with 1 free run a day, then 1 golden fish a run, milestones up to 50, and a "Mouser" title.
- Derek said both games can sit side by side, then said "put mouse dash on pause". **Nothing is built.**
- Only Circle Streak's free daily game was built (#3318). #3296 stays open for Mouse Dash.

## Other open design items
- **#3298 Lucky Charm:**
  - A Golden Fish Market perk: +0.1 overall Luck per level, 3 levels at 100, 250 and 500 fish, inside LuckMax.
  - Never sold for Robux. Spec in `new-activities.md` §5; not built.
- **#3162 Tutorial cutscene:**
  - Research posts the tutorial read on Nov 12 at about 10:45 UTC.
  - If the steps hold, unblock step 1 (IntroAutoPlay false).
- Review the halved pity timers on 2026-11-16.
- Optionally update the GDD's nights and caps lines once #3253 (economy v8 build) has merged.

## Open Derek decisions and steps
1. **Met the Owner badge:** create it in Creator Hub (Experience, then Badges, then Create) as "Met the Owner" with an icon, then put its id in `Config.Badges.metOwner`. It's 0 now, so nothing is awarded.
2. **Mystic Pool restart publish:** a yes is needed when the save step is ready.
3. **Mystic Pool model:** Derek2 said "looks good get a model draft". A draft generator was started but not finished or run: `tools/mystic-pool/mysticpool.py` (fixes needed are listed in `Design Agent.md`). Whoever owns models picks it up.
4. **Mouse Dash:** resume or drop (paused).

## Handy
- Keep-both merge script for decisions.md: a regex over the conflict markers that writes main's side, then ours. It's simple to rewrite if lost.
- Local checks, from `games/cat-cafe/tools/cloudcheck`:
  - `node run-tests.mjs --filter X`;
  - `node analyze.mjs --tests`;
  - stylua 2.x via `npx @johnnymorganz/stylua-bin`.
  - Skip the full uigate locally; CI shards it.
