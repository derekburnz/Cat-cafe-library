# Event countdown icons (#2488, parent #2483)

Model-Agent, 2026-11-08. The live game icon (icon D, Rainbow Pounce; checked against the live icon through the Roblox thumbnails API) dimmed, with a white outline hourglass, gold sand and a bold LuckiestGuy label, in the style of Derek2's three examples. All 512x512 PNG, RGB.

| File | When | Sand |
|---|---|---|
| `CatCafe_GameIcon_Event_3Hours.png` | T-3h | top bulb full |
| `CatCafe_GameIcon_Event_Now.png` | the event start | running |
| `CatCafe_GameIcon_Event_NewUpdate.png` | after, if an update ships | bottom bulb full |
| `CatCafe_GameIcon_Normal.png` | back to normal | (a copy of the live icon, unchanged) |

`event-icons-sheet.png` shows each at 512 and at 150 px (the readability check). `hourglass.py` rebuilds them: `python3 -I hourglass.py <icon.png> <fonts dir with LuckiestGuy.ttf> <out dir>` (PIL; the font is Google Fonts' Luckiest Guy). If the live icon changes, run it again on the new icon.

Uploads need Derek's OK (Tools-Agent does them). The PNGs also land in the repo at `assets/cat-cafe/exports/game-icon/` in a Model-Agent PR so store-media can read them by path.

## Moderation pre-check uploads (Tools-Agent, 2026-11-08, Derek2's OK)
Uploaded as group-owned Images, "Reviewing" at upload. The live icon is unchanged.
- 3 HOURS: rbxassetid://97915245994355
- NOW: rbxassetid://118803755133215
- NEW UPDATE!: rbxassetid://75499160125503

## Experience Event picture (launch-ops step 2), 1920x1080
- `CatCafe_Event_CafeParty.png`: "CAFE PARTY!" with labels for the full first event: LUCKY + GOLDEN + RAINBOW (the stacked days), x2 MONEY and RARE CATS (the showers). Use it only when the event really has all three.
- `CatCafe_Event_CafeParty_TitleOnly.png`: the title only, for an event with a different mix.
- `event-picture-small.png`: both at 480 px wide.
- The scene is a rainbow Mythical (Wisp), a golden cat, tips and fish coins, and balloons (`render_event.py`, then `compose_event.py`; both need the ad render kit in Model-Agent's scratch copy of Tools-Agent's store-render-scripts).

## Event picture pre-check uploads (Tools-Agent, 2026-11-08, Derek2's OK)
Group Images, "Reviewing" at upload: CafeParty 117982977107803, CafeParty_TitleOnly 123198961792480.
v2 (cats about a third bigger, Derek2's big-hero rule, PR #2542): CafeParty 97299030527283, CafeParty_TitleOnly 89987785163559. These replace the two ids above.
