# Funnels and stats summaries: what changes (Research-Agent, 2026-11-09)

Goal (Derek2): keep tracking drop-offs and problems accurately. Keep the up/down change markers in every report.

## 1. Step names match the real tutorial
The tutorial strip has 5 steps: catch the cat, give it a job, buy a table, buy the Bait bowl, put Kibble in. The report now uses those words. Code names stay the same, so history lines up.

| Code event | Report label | What it means |
|---|---|---|
| catch_card_opened | Close enough to catch (prompt shown) | The stray's catch prompt appeared |
| first_checkin | Brought first cat home | The first cat checked in at the cafe |
| first_role_assigned | Tutorial 2: gave a cat a job | |
| first_customer_served | Cats served the first customer | Automatic once a cat has a job |
| first_table | Tutorial 3: bought a table upgrade | Was "First table" |
| first_tip_collected | Cats earned the first tip | Automatic; was "First tip collected". The player does nothing |
| bowl_bought | Tutorial 4: bought the Bait bowl | |
| first_bait | Tutorial 5: put Kibble in the bowl | |
| first_bait_arrived (new) | Bait cat arrived | |
| first_bait_resolved | Tamed or let go the bait cat | Needs a tap at the bowl |
| first_rescue_done | First rescue (not a tutorial step) | |

Steps the player does are marked "Tutorial n". Automatic steps are marked "(automatic)", so a drop on an automatic step reads as "left while waiting", not "missed a tap".

## 2. Missing steps added
The steps above were missing from the funnel table: brought first cat home, gave a job, bought the Bait bowl and bait cat arrived. That hid where people stop between catching and the bait.

## 3. New events from v469 (16:02 UTC today), read by analytics.sh (PR #2787)
- **Where leavers stopped (quit_state):** a table of the furthest step, the place (cafe, area, town), carrying a cat or not, bait or no bait, and device. This answers the 2-to-5-minute question directly.
- **Time per step (step_time):** a "minutes in" column next to every funnel step, so a slow step shows even when few people quit on it.
- **Bait timing:** the average wait to arrival and to resolve. The wait changed from 120 s to 45 s at 16:02, so comparisons start fresh from then.
- **Catches by area and rarity (cat_caught_area):** Desert and Ruins finally show up.

## 4. Device split as columns
Phone, Computer and Tablet each get a column in the funnel table, with % of start, instead of a sentence under it. A device gap then shows on the row where it opens.

## 5. Easier summary to skim
The top of every report runs, in order:
1. One line: the biggest change since the last report, with ▲ or ▼ points.
2. "Changed since last report": the three steps that moved most, with ▲▼ points.
3. "Biggest leak now": the step, how many were lost, minutes in, and the device that's worst.
4. "Doing next": at most 3 actions, each naming who does it.

Tables come after that.

Other changes:
- Rows under 20 players are greyed out and marked "small".
- The "before" column is always the previous report, labelled with its game version, not "this morning".
- When a step's rule changed (like the bait wait), its row says "rule changed" instead of a ▲▼ that compares unlike things.

## 6. Nothing needed in game code
All the events exist now. Names don't change. PR #2787 only reads them.
