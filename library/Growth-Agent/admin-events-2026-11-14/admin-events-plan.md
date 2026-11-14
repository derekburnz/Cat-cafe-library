# Admin events for update days (Growth-Agent, 13:20 UTC Nov 14)

Derek 13:13 UTC: "admin abuse events ... like all the big games do ... a big wheel for the players to spin for OP rewards ... 20 trait rerolls/200 gold fish as the worse rewards ... or op admin events like 4x food bowl speed to spice up updates" and "can think of more ideas".

Rules: everything free, nothing sold or needing Robux, odds shown on screen, the same for every player in every server, at most one event block per update day so it stays special. Builds on what exists: CafeEvents schedule in a DataStore (every server starts within a second), its money multiplier, Luck, forced day kinds (lucky, golden, rainbow), shower cats, EventReward, and the Spin Wheel's server-side pick.

## The menu
| # | Event | What happens | Length |
|---|---|---|---|
| 1 | **Admin Wheel** | A giant wheel drops into Town Square; every player online gets 1 free spin (a button, no walking needed). Prizes below. | 2 min to spin |
| 2 | **Bowl Frenzy** | Every bait bowl lures 4x faster. | 15 min |
| 3 | **Cat Storm** | Strays rain over every area, Mythical and better 10x as likely. | 10 min |
| 4 | **Golden Hour** | Gold coats 10x and rainbow coats 5x on every catch (golden and rainbow day kinds forced on). | 15 min |
| 5 | **Money Storm** | 5x cafe income for everyone, on top of passes. | 10 min |
| 6 | **Trait Party** | Trait rolls cost nothing and roll with +1 rarity luck. | 10 min |
| 7 | **Secret Hunt** | 3 dark Secret cats hide around the map; anyone who finds one keeps it; when all 3 are found everyone online gets 100 golden fish. | until found, 15 min max |
| 8 | **Fish Fountain** | The Town Square fountain sprays golden fish to pick up. | 5 min |
| 9 | **Crate Drop** | Golden crates parachute to random spots in every area; first to touch opens it, everyone nearby gets a share. | 5 min |
| 10 | **Speed Rush** | Speed Shoes for all and the cannon flies twice as far. | 10 min |

## Admin Wheel prizes (8 slices, odds printed on the wheel)
| Prize | Odds |
|---|---:|
| 20 trait rerolls | 22% |
| 200 golden fish | 22% |
| 5 golden crates | 15% |
| Potion chest: 10 Big Money, 10 Lucky, 10 Swift | 15% |
| 1 hour of 3x money (personal) | 10% |
| A Mythical cat from the newest area | 8% |
| 50 trait rerolls and 500 golden fish | 6% |
| JACKPOT: a Secret cat | 2% |
Worst prize = Derek's floor (20 rerolls or 200 golden fish). Pays at once on the server, so leaving mid-spin keeps the prize. One spin per account per event.

## How it runs
- Scheduled in the CatCafe_Events store like the parties, so all servers fire together; Derek can also fire one live with an owner command (`admin wheel`, `admin bowl 15`) that writes the same record.
- 2 minutes before: banner "ADMIN EVENT IN 2:00" plus a chat line and a sound; at start a full width banner with the event name; the HUD shows a small timer while it runs.
- Old servers that start mid-event join it under way (as Cafe Events do now).

## Update day flow (fits the restart rule)
Restart, then the 30 min Update Party (2x money) as now, with admin events inside it:
- +2 min: Admin Wheel (everyone online)
- +8 min: Bowl Frenzy (15 min)
- +20 min: Cat Storm (10 min)
- +29 min: second Admin Wheel for everyone still in
The event card and in-game Interested ask say "Admin events at 3 PM ET" to pull players in for the restart. Swap the middle events each update so they stay fresh.

## Why it helps Home recs
Players stay the full 30 min (playtime, qualified sessions), come back for the next update (play days) and bring friends (co-play). Watch the same guardrails: events must not cut day 1 return; check that the golden fish and reroll prizes do not empty the Trait Token sales the following days.

## Read
CCU around each event, event_join and wheel prize counts, session length on update days against normal days, Trait Token and golden fish sales the 3 days after.
