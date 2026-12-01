# Return levers read for GE (Nov 24 13:35 UTC, covering Nov 22 and 23 UTC)

Source: the Creator Hub gateway, CustomEventCount, all saves. Custom events carry no acquisition source, so this cannot be split to Home rec players. For scale, Home rec sends about 20 players a day and about 1 of them comes back the next day (D1 5.0% on Nov 21, 5.6% on Nov 22).

**How many came back (the base for every line below):**
- daily_gift days_2 + days_3: 40 (prize 31, cat 9).
- return_card shown: 40.
- So roughly 40 returning sessions over the two days. That fits about 1,050 new saves on Nov 21 and 22 with D1 of 2.8 to 3.0%.

| Lever | Numbers | Read |
|---|---|---|
| return_card | 40 shown: next 22 (yes 4, no 18), milestone 17 (yes 2, no 15), none 1, hook 0 | Only 6 of 40 are yes (15%). The hook kind never fired. |
| offline_claim | 13 claims: capped 6, 0-14 3, 15-59 2, 60+ 2 | About 1 in 3 returners claim. Half of the claims hit the cap. |
| tomorrow_board | 85 outcomes: tap 42, ok 27, closed 9, remind 7 | Half tap through. The board is seen and used. |
| daily_treat | 76 events, no fields set (fields 1 to 3 are empty) | Day 2 claims cannot be told apart from other days. Needs a day field. |
| quick_return | 0 | Never logged. |

## Weakest
1. **The return card.** 85% of returners get "no" on it, and the hook line never shows.
2. **Offline earnings.** About two thirds of returners never claim. Half of those who do hit the cap, so the card under-sells long absences. The capped value may be too low to feel worth coming back for.
3. **daily_treat logs no fields,** so its day 2 claim rate can't be read until GE adds a day field.
