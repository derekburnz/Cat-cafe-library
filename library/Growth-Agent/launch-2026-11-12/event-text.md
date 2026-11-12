# Thursday update: event card and announcement text (draft 2, 2026-11-12 01:15 UTC)

Release: Thursday 2026-11-12, 5:00 PM Toronto (22:00 UTC). Nothing is scheduled or posted until Derek has seen the picture and this text.

## Event card (the Notify Me card with the countdown)
- **Title:** BIG UPDATE! Mystic Pool + Mouse Dash
- **Subtitle:** Free 100 golden fish at launch!
- **Category:** New content
- **Start:** Thu Nov 12, 5:00 PM Toronto (22:00 UTC)
- **End:** Thu Nov 12, 6:00 PM Toronto (23:00 UTC), the end of the launch party
- **Picture:** from Model-Agent (16:9), shown to Derek first
- **Description:**

  Our biggest update yet lands Thursday at 5 PM ET!

  MYSTIC POOL: Sage Sorrel the wizard cat gives your cats traits. Drop a cat in the pool and watch the colour change. The rarer the colour, the better the trait. Everyone starts with 5 free rolls.

  MOUSE DASH: a brand new Cat Arcade game. Bop the mice, let the napping kittens sleep and climb the daily leaderboard. One free run every day.

  UPDATE PARTY, first hour only: 2x money, extra luck, a Lucky, Golden and Rainbow day all at once and cat showers. Plus 100 free golden fish for everyone in the game 3 minutes after the update.

  Tap Notify Me so you don't miss it!

## Group announcement (same picture)
BIG UPDATE Thursday at 5 PM ET! Meet Sage Sorrel at the new Mystic Pool and give your cats traits (5 free rolls for everyone). Play Mouse Dash, the new Cat Arcade game. Update Party for the first hour: 2x money, extra luck, Lucky + Golden + Rainbow day and 100 free golden fish for everyone in the game. Tap Notify Me on the game page!

## After the update is live
- Update line (60 characters max, one every 3 days; the last one went out late on Nov 9, so it may not be allowed until about an hour after launch): "Mystic Pool + Mouse Dash are live! Give your cats traits" (56)
- Restart warning banner: "Update in 10 min! Stay for 2x money and 100 free golden fish"
- Giveaway banner, 3 minutes after the restart: "Thanks for playing! 100 golden fish for everyone!"

## To confirm before it goes out
- Boosts are from the spec (#3420): one event "Update Party", 22:00 to 23:00 UTC, Lucky + Golden + Rainbow days, money x2, luck +0.5, 4 showers. The gift is 100 golden fish at 22:03 UTC, once per account.
- Everything named must be live at 22:00 UTC (traits and Mouse Dash are switched on with the restart publish). Cut any line that slips.
- Derek mentioned "whatever other big change I am missing": candidates are the titles tab in the bag, the Swift Paws pass change and the shorter nights. Left out for now to keep the card short.

## How it gets scheduled
- The card: `events.yml` action `roblox-create` (owner key, through Actions), with the picture's asset id after upload. The Roblox tile then shows the countdown badge by itself. Gameplay-Engineer dispatches.
- The in-game hour: `events.yml` action `add` (60 minutes, 2x money). It is refused as a "big" event (the last big one was Nov 9, under 6 days ago), so it goes in as a normal event or the rule is changed.
- The group announcement: no tool posts it. It needs Derek, or Claude in Chrome on his PC.

## Card version B (01:25 UTC; Roblox refused version A with InvalidTitleOrDescription)
Same meaning as the text Derek OK'd, shorter and plainer for the Roblox filter and limits.
- **Title:** Mystic Pool and Mouse Dash
- **Subtitle:** 100 free golden fish!
- **Description (one paragraph):** Big update Thursday at 5 PM ET! Meet Sage Sorrel the wizard cat at the new Mystic Pool and give your cats traits, with 5 free rolls for everyone. Play Mouse Dash, the new Cat Arcade game, with one free run every day. Update Party for the first hour: double money, extra luck, cat showers and 100 golden fish for everyone in the game. Tap Notify Me so you don't miss it!

## LIVE (about 01:55 UTC Nov 12)
- Event: https://www.roblox.com/events/4928565040176562804 (id 4928565040176562804), created by hand in Creator Hub on Derek's desktop PC.
- Title "Mystic Pool + Mouse Dash", subtitle "100 free golden fish!", the full five-paragraph description as approved, Nov 12 22:00 to 23:00 UTC, New content, public.
- Roblox limits: title and subtitle about 25 characters each, description 1,000. Line breaks are fine.
- Group announcement posted on Creampuff Games: title "BIG UPDATE Thursday 5 PM ET", approved text, picture, event link. "Notify all members" left off.
- Screenshots on the PC: `C:\Users\Derek\Downloads\catch a cat cafe\launch-2026-11-12\`.
