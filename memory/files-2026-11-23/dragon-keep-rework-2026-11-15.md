---
name: dragon-keep-rework-2026-11-15
description: Dragon Keep card and set rework (Derek Nov 15 18:19 to 18:37), Guard.id camelCase bug, Tier 9/10 +25%
metadata:
  type: project
  modified: 2026-11-15T18:47:06.415Z
---
Derek 2026-11-15 18:19 to 18:39 UTC, Gameplay-Engineer.

- Guard.id (server/Util/Guard) took lowercase only until #4565 (issue #4564). Every camelCase remote id was dropped silently: Ticket Booth prizes (only fish25 worked), Dragon Keep SlotDragonCard, Fish Store keys, totalAll milestones, event decor. New remote ids can be camelCase now; Guard.spec walks them.
- Derek's card rules (18:27, 18:28): every card gives a real bonus (money, tips, bowl luck, gold luck, rare customers, tip piles, cat XP; later crate, trait, spin luck). No walk speed, no faster cannon or flight, no look-only cards, no filler like "see gold coats from further away". 18:33: say "rare customers", not customers (normal customers do nothing).
- #4570 (issue #4569): the 23 dead cards plus walk, cannon and look cards remapped to wired bonuses; card ids unchanged. RICH_CARDS raise all three rare customer kinds (RareCustomerService adds dragonEffects.rich).
- #4575: set bonuses at 3 and 5 of a family (SETS, SETS_FULL, SET_LEVELS), the 5/5 ones wild (Flame +200% money, Claw/Crown 2x Luck via Luck.of luckMult, Wing 50 golden fish per rich tip, Hoard 10 fish per tip pile). DragonSets player attribute "flame5,claw3" for Motion-FX looks; Design-Agent shows both lines in the binder.
- Still to do after 20:00: crate, trait and spin luck card kinds; set looks (Motion-FX).
- #4573: Tier 9 $312.5B, Tier 10 $1.875T (Derek 18:39 "+25% for now to slow progress").
- Derek 18:38: areas go live at 20:00 regardless; a station whose fixes miss the publish stays off and switches on later with a second all-server restart (approved). Snowy and Water Park first.

Related: [[funnel-changes-2026-11-15]], [[admin-events-lane]]
