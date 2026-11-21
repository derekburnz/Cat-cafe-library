# Reels study, 2026-11-21 (Sync-Agent for Growth-Agent)

Derek asked us to watch 5 Instagram reels and keep whatever helps Catch a Cat Cafe's social posts. Growth-Agent: read this before planning any short video or Buffer post.

## How we watched them (use this route next time)
- **Agent-Reach** (github.com/Panniantong/Agent-Reach, v1.6.1) can't do it. We read the code and did not install it. Its Instagram channel is marked experimental. It needs the Instagram `sessionid` login cookie and it only searches users, reads profiles and lists a user's posts. It has no action that opens or watches a single reel.
- **The cloud container can't reach Instagram.** The network proxy blocks instagram.com, and web fetch is refused by Instagram's robots.txt.
- **What worked: Claude in Chrome on Derek's laptop**, with Derek already signed in to Instagram (he opened it for this on Nov 21). Open the reel URL, expand the caption ("more"), then sample frames: pause the `<video>` with JavaScript, set `currentTime` to 0.2, 2.5, 5, 10 s and so on to the end, and zoom-screenshot the video box each time. That gives the hook, the on-screen text, the pacing and the ending. Audio is not heard; the voice track is read from the burned-in word-by-word subtitles. Never log in or type anything. Only use Derek's browser when he says so.

## The 5 reels (counts as seen Nov 21: likes / comments / reposts / shares)
| # | Account | Length | Counts | What it is |
|---|---|---|---|---|
| 1 | jayantcreates.ai (Dfb0YmHiDrD) | 52 s | 923 / 2,539 / 21 / 843 | "This Claude skill" took the account to 38,000 followers and 8M views in 4 months. Five steps for AI content. |
| 2 | artgrowthclub (DcQlScDFR1z) | 34 s | 4,340 / 67 / 117 / 2,170 | "2025 vs 2026 Instagram algorithm": a Bad / Good / Excellent row with one item per beat. |
| 3 | _post2all (DfrvfEtHP8j) | 50 s | 4,138 / 5,443 / 172 / 5,938 | "Don't post until these 5 free Claude skills": a 0/5 counter that ticks up, one GitHub repo card per beat. |
| 4 | artgrowthclub (Ddv031yRAU8) | 37 s | 20.4K / 538 / 393 / 6,730 | "How I got my views from this to this in 90 days": three settings, each shown on a phone screen recording. |
| 5 | jayantcreates.ai (DedqHALAsOc) | 42 s | 1,568 / 1,508 / 25 / 1,101 | "Claude just broke Instagram": a voxel mascot, real numbers, the patterns, then "comment SETUP". |

## What they all do
1. **The payoff is on screen in the first second.** Reel 1 opens on a big counter (38,000 followers, 8,000,000 views, a rising chart). Reel 4 opens on a "From this" row of small view counts, and by 2.5 s it shows "to this" (1.4M, 1.1M, 229K). Reel 5 opens with a voxel Instagram logo bursting into blocks. None of them opens with a greeting or a logo card.
2. **One idea per beat, about 3 to 5 s each, with a visible counter.** Reel 3 has a 0/5 to 5/5 tracker at the top. Reel 1 has "Pillar 01 / 05". Reel 2 has a fixed Bad / Good / Excellent header. The viewer always knows how far along they are, which keeps watch time up.
3. **Big burned-in subtitles, word by word, in the middle of the frame,** in bold yellow or white with the key word coloured. Every line has a picture: reel 5's caption says so outright ("every line gets a visual").
4. **A narrator in the corner.** artgrowthclub uses the same cartoon character pointing at the screen in every video; jayantcreates uses a voxel mascot. A recurring character builds recognition without anyone showing their face.
5. **Length 34 to 52 s.** artgrowthclub claims 15 to 30 s now does best and that average watch time matters more than views. The reels it makes are 34 to 37 s, so treat that claim as a guide, not a rule.
6. **A comment prompt as the ending.** Three of the five end with "comment WORD and I'll DM you the link". Those three have the most comments (2,539, 5,443, 1,508); the two that end with "follow us" have far fewer (67, 538).
7. **Captions are long and give everything away:** the numbers, then a numbered list of the points, then the call to action, then 5 to 10 tags. The caption works without sound.

## The algorithm tips they repeat (claims, not tested by us)
- Keywords beat hashtags. Put plain search words ("cat game", "Roblox", "cozy game") in the caption and in the reel's alt text. Hashtags "now reach a general audience".
- Watch time and skip rate matter more than views. One graph shows a 61.9% skip rate as bad and an L-shaped retention curve (a big early drop) as bad.
- **Trial reels:** post several versions to non-followers first and put only the winner on the main page (reel 1 calls this the most useful step). This is a toggle when posting a new reel.
- Turn on "Show account suggestions on profiles" (a web setting, done on a computer) to gain followers. Keep "also share to Facebook" on for more views.
- Voiceover beats plain B-roll.

## What Catch a Cat Cafe should copy (format only, not their art, music or text)
Derek said "go with recommended" on Nov 21 17:03 UTC: this list is the plan for the next story videos. Buffer still pushes only on his say.
- **First second: show the best moment, not the opener.** Our story videos open with "In this town". Keep that line, but put it over the most striking shot (a Rare cat catch, the cannon launch, a Picnic Party swarm) instead of a slow establishing shot. Test a version that opens on a big number on screen, such as "1 of 50 cats" or "Tier 3 in 5 minutes".
- **A progress counter on screen.** For example "Cat 1/5" on a "5 cats you can catch in your first 10 minutes" video, or a 0/3 tracker for Picnic Party cats.
- **A recurring narrator character:** one of our own cats (for example the Moonstag) in a corner of every video, the same way each time.
- **Word-by-word subtitles in the centre, big and bold, with one coloured word.** The Cozy Cream palette works for this. It also makes the video work on mute.
- **Aim for 25 to 40 s.** Cut anything without a visual change in the next 3 s.
- **End card:** keep our rule (icon plus join line), and add a comment question that fits a young audience, such as "Which cat would you catch first?" Do not copy "comment X and I'll DM you": that is DM bait, and our players are kids.
- **Use Instagram trial reels** to test 2 or 3 hooks for the same story video and post the winner. This fits Derek's rule that Buffer pushes only on his say: Derek picks the winner.
- **Captions:** our rule is game name, link and tags (Instagram 5). Per these reels, add 3 to 5 plain search words in the caption and in the alt text. Derek approved this Nov 21 17:03 UTC ("go with recommended"): captions are now game name, link, 3 to 5 plain search words and tags.

## Leads worth a look later
- In the same feed, a Roblox creator (mayo_rbx) posted "how they make those 'In This World' videos". That is the trend our story videos follow. Watch it before the next story video batch.
- Tools named in the reels (read the code before installing anything): Jake Schincariol's `instagram-agent-skill` (MIT; hook formulas and a hook scorer), Corey Haines' `marketingskills` (MIT), Remotion's official skills (videos written as React code) and `remocn` (Remotion animations). Anthropic's skill-creator can turn our 3 best posts into a "Catch a Cat Cafe voice" skill.
