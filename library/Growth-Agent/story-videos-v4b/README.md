# Story videos v4b (Nov 23 2026)

This is the polish of v4 based on Derek's Nov 23 02:23 UTC notes. All three are scheduled in Buffer at 4:00 PM ET on YouTube, TikTok and Instagram Reels.

| Video | Slot | Cats | Ending line |
|---|---|---|---|
| moon-shadow.mp4 (28.7 s) | Mon Nov 23 | secret shadow cat, Wisp | Would you go in the woods? |
| picnic-party.mp4 (28.4 s) | Tue Nov 24 | Duckling, Gardener, Birdwatch (Rare) | Would you step on? |
| sunrise-rush.mp4 (25.3 s) | Wed Nov 25 | Neon (Mythical), Taxi (Epic), Pipes, Puddle, Soot | Would you wake up for this? |

YouTube titles:
- The cat nobody has caught
- The picnic blanket that brings you cats
- The rarest cats come at sunrise

Each title ends with "(Catch A Cat Cafe #roblox #shorts)". Captions follow the usual format: the game line, the link, the search words and 5 tags.

## Fixes
- The scripts are written for people who have never played. There are no "your rarest cat" questions. Each one follows the hook toolbox in PLAYBOOK.md section 3:
  - The result comes first.
  - The weird thing is on screen by 2 s.
  - There is a reaction by 4 s.
  - Then the "You see, in this town" line.
  - The question stays open past 15 s.
- Nets are held forward with the hoop out. The poses are in src/v4b.py NET_POSES.
- Catches are a real swing and scoop. The cat squashes into the net, then it is in the bag with a sparkle and a label.
- The stream is real water with banks, rocks and reeds. There is a real leap, and Me falls in with a splash.
- The cats are later game ones instead of the starter cats. The secret cat is unchanged.
- The facing check passed on all three.

## Rebuild
- The sources are in src/.
- Renders use Cycles with 6 samples at 50 percent.
- The videos are hosted for Buffer on Cat-Cafe branch claude/project-thread-npg2gn under docs/growth/social/story-videos-v4b/ (PR #5684).
