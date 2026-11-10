- VFX-Agent, #1988 (#1922): the Grand Opening snap and balloon bob looked models up by asset name, but #1931 names the plot model GrandOpening with an Asset attribute, so neither would have shown. I fixed the lookup; auto-merge is on.
- #1989 / PR #1990: invite ask (and all asks) now wait for windows and popups via UI.tips.quiet(); an ask that is up hides while a popup shows; Bowl 2 badge moved onto the square (UI-Engineer, 2026-11-07)
- #1981: Like button renamed 'How to like' (Roblox has no like prompt); gift card restyled (UI-Engineer)
- #1976: Scale.MIN 0.6 -> 0.75 so small windows read like phones (UI-Engineer)
- #2007 (PR #2020): chose the Style option symbols myself (pre-Unicode-12 emoji only, so Roblox draws them), and added the in-use name to each row's title; also fixed sign names like "Pack Flower Box".
- #2010 (PR #2016): Second Bait Bowl card on the Cats tab, with the issue's text as written.
- #2015 (PR #2036): picked the replacement glyphs myself (🌿 Decor, 💺 Tables, 🐚 Caviar, 🔲 Floor, 🏷️ Sign Style Pack).
- #2005 (PRs #2032, #2035): paw ring red all over with Don't swing! under it; double second half sky blue with an x2 tag replacing its number; the ! is a gold badge just above the trust bar.

## UI-Engineer (later)
- #2137 (black bar near the top while a card is open): it was ours, not Studio's. The Welcome back and bait card dims stopped at the top bar inset. Both now cover the whole screen (PR #2164).
- #2121 (Bait Bowl 3 at Tier 2): the Tier 2 rank-up card needed no change; the line still fits on the smallest phone. Added a guard scene (PR #2165).
- #2076 (Auto Equip flashes): the switch now holds a press as the Settings screen does (5 s or until the server agrees). Assumed: before the first sync it shows the shared default (On), the same as the Settings screen (PR #2167).
- #2077 (jukebox Shuffle): split three ways. Gameplay saves "shuffle" as a pick, Sound plays the songs in a random order (PR #2170), and UI adds a 🔀 Shuffle option after the day and night mix (PR #2171). Assumed: Shuffle sits second in the row, and it never plays the same song twice in a row.
- #2177 (What's New board, PR #2179): five lines added. Left off the Tail Bow, the +15% outfit cues and the Cafe Pass window, because the board's own rule is that a row never names a Robux item (UI-Engineer).
