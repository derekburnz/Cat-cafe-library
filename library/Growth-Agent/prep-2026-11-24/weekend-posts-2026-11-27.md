# CHANGED Nov 24 15:40 UTC (Derek, 15:23 UTC): Christmas is the game's last update and moves to Sat Nov 28, 12 PM ET (17:00 UTC). Ads are ended.
New slots (all ET):
| Slot | Video | Notes |
|---|---|---|
| Fri Nov 27, 4 PM | snow_globe teaser | The line is "...and tomorrow at noon, you can walk inside it!" End card: icon plus "Sat 12 PM ET on Roblox". |
| Sat Nov 28, 12 PM | snow_globe launch cut | The same render with the line "...and today, you can walk inside it!" and the end card "Out now on Roblox". Posted at the launch minute. |
| Sun Nov 29, 11 AM | rainbow_coat | Evergreen. |
- cannon_commute is dropped.
- Voice: keep the current voice (Kokoro af_bella). Derek dropped the voice work at 15:24 UTC, so no re-voicing.
- Group posts: Fri Nov 27 "TOMORROW at 12 PM ET", and Sat Nov 28 17:00 UTC the launch post (christmas-launch-pack.md text with the dates changed).

# Weekend posts, Fri Nov 27 to Sun Nov 29 (Growth, prepped Nov 24)

Three story videos in the v4c kit, for people who have never played. Every one follows the rules Derek has already approved:
- It opens with "In this town" over the strongest shot. Never "you see".
- The payoff is on screen in the first second, with a reaction by 4 s.
- It runs 23 to 30 s, with word-by-word subtitles.
- It shows later-game cats, and nets are held in the fist, angled forward, with the mesh trailing.
- It ends on the Moonstag icon card, the join line and a kid-safe question.

Captions are the game name, the link, 3 to 5 plain search words (also in the alt text) and tags.

| Slot (ET) | Video | Pillar | Why this one |
|---|---|---|---|
| Fri Nov 27, 4 PM | snow_globe: Christmas teaser | New | Ties in with the Fri Nov 27 group post ("8 Christmas cats to keep"). Only dark shapes. |
| Sat Nov 28, 11 AM | cannon_commute | Fun movement | Not made yet. The cannon is the most "only in this game" moment. |
| Sun Nov 29, 11 AM | rainbow_coat | Rare find | Rare-find posts did best so far (story 3, 2,560 views). |

Production: write and voice the scripts, render each one (about 55 min with final.sh), and post the MP4s to Derek in the Growth thread by Thu Nov 26. Buffer gets them only after Derek says OK.

## 1. snow_globe (Fri Nov 27)
"In this town, a giant snow globe sits in the middle of the square, and on December first, you can walk inside it! There's a whole village in there. And eight cats nobody has ever caught. I've only seen their shadows... Which one would you catch first?"
- Shot 1: the globe in Town Square at dusk, with snow falling and a light pulse inside it.
- Shot 2: Me presses against the glass, and the camera pushes into the village.
- Shot 3: eight dark cat shapes with a 0/8 counter at the top, one shape ticking per beat.
- Shot 4: one shape's eyes glint.
- End card: the icon, then "Dec 1 on Roblox".
- Rules: dark shapes only, no names, no "limited time". Say the date only.
- Models: CatCafe_Snowglobe_Set and Portal from main 8eb118371, as in Model-Agent's Christmas set.
- Title: "There's a village inside this snow globe (Catch A Cat Cafe #roblox #shorts)"

## 2. cannon_commute (Sat Nov 28)
"In this town, nobody walks to the park. You get in the cannon. BOOM! I landed right next to a cat I'd never seen... and it was a Rare! Would you ride the cannon?"
- Shot 1: mid-launch, in the air over town.
- Shot 2: Me lands with a dust puff.
- Shot 3: a Rare Park cat with its label.
- Shot 4: the swing and the scoop.
- Shot 5: a replay of the launch from the ground.
- Use a later-game Park cat, not the starter cats. Check Config for which Park cats are Rare.
- Title: "The fastest way to the park (Catch A Cat Cafe #roblox #shorts)"

## 3. rainbow_coat (Sun Nov 29)
"In this town, some cats are born with a rainbow coat. Almost none of them. I'd caught hundreds of cats before I saw one... and it was right behind me! Would you have spotted it?"
- Shot 1: a rainbow-coat cat shimmering in close-up.
- Shot 2: Me catching ordinary cats in a fast montage, with a counter rising.
- Shot 3: the rainbow cat walks past behind Me.
- Shot 4: Me turns, swings and catches it.
- Shot 5: it lands in the bag with a sparkle.
- Odds: read the real Rainbow coat chance from games/cat-cafe/src/shared/Config.luau before writing any number. The Nov 18 plan says 1.5% on the net. Never make up a "1 in X".
- Title: "The rarest coat a cat can have (Catch A Cat Cafe #roblox #shorts)"

## Before rendering
- Check the Moon Shadow, Picnic Party and Sunrise Rush results on Wed Nov 25 (YouTube Studio, TikTok and Instagram watch time). If one opening clearly held viewers longer, rewrite these three openings in that style.
- Nets and lighting: use v4b.py from story-videos-v4c/src, which has the fist grip, NET_ROLL and the shadowless fills.

## Holes in the calendar
- Thu Nov 26 is US Thanksgiving. Post nothing; the next post is Friday's teaser.
- Mon Nov 30 "TOMORROW" teaser: reuse snow_globe with a "TOMORROW" end card. It needs only an end-card re-render, about 5 min.

## Cast (Model-Agent, Nov 24 01:48 UTC)
Kit: Model-Agent/video-cast-2026-11-24/ (README, cast_sheet.png, rainbow_candidates_sheet.png)
- cannon_commute: Me lands next to Explorer Cat, a Rare Park cat (CatCafe_Cat_Bengal).
- rainbow_coat:
  - The hero is Mage Cat with a rainbow coat. src/rainbow_coat.py matches Effects/Rainbow.luau, and keyframe_flow() makes the bands flow.
  - The montage uses Fennec, Camel, Jester, Rogue, Hieroglyph and Torch.
  - The odds are Config.RainbowChanceNet 0.015, which is 1.5% on the net.
- snow_globe: the shapes come from Model's Christmas cut-outs.
- Every cat's nose points along -Z in Roblox, which is -Y in Blender.

## Voice (Nov 24 14:02 UTC)
ON HOLD (14:36 UTC: Derek rejected all 3 takes; not the trend voice. Options: ElevenLabs Starter $6/mo for the real Alex, or new designed takes. The voice thread will report.) VoiceStudio take 1 is rendered for all 6 scripts at Growth-Agent/voice-test-2026-11-24/voicestudio/<slug>/. Each folder has voice.wav, words.json and script.txt.

Lengths:
- snow_globe 12.6 s
- cannon_commute 7.8 s
- rainbow_coat 8.8 s
- Moon Shadow 26.1 s, Picnic Party 24.5 s and Sunrise Rush 22.9 s (the live videos)

cannon_commute and rainbow_coat are short. After Wednesday's read, add a beat to each so they reach about 15 s, and send the new lines to the voice thread (cmsg_012hGbuCP9ue81YZJneE2MoZ9Y9hXkQucihNvZ8E8yRDBA). If Derek picks take 2 or 3, everything is re-rendered in about 20 min.

To use one: copy the voice.wav and words.json into the kit's videos/<slug>/audio/ in place of the Kokoro step.
