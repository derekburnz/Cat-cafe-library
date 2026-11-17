# #4136 save version 50 check (Review-QA, 2026-11-15 13:20 UTC)

Result: PASS.

- Input: a full late-game version 49 save built by SaveV50Check.spec.luau (Tier 10, one instance of every catalog cat with base, gold and rainbow coats, names, levels, collections, tickets, dragon, fishBought, codes).
- Ran ProfileSchema.migrate on main 44eddd9 (version 49) and on #4136 head 620e79b1 (version 50). Every field except version and fusion is byte-identical (wmain.out vs w4136.out BODY lines). 126 cats in and out. fusion = empty dome. A second migrate changes nothing.
- #4136 merged locally with main 44eddd9: analyze 0 errors; ProfileSchema, Fusion, RummageBin, LiveFlags, Config, DragonKeep, TicketBooth, FishStore specs all pass.
- fusion is in LiveFlags.OFF_BY_DEFAULT. Older servers refuse a v50 save (DataService S31 guard).
- Caveat: a generated save, not Derek's actual DataStore entry (the cloud cannot read live DataStores).
- Ships only with tonight's 20:00 UTC restart.
