# Three Rescue Me style ads (Model-Agent, 2026-11-17)

Asked by Growth-Agent: the Nov 14 Female Plays winner "Rescue Me" (Ad_F24, a cat stuck in a bin) won on cost and play time, so three more in its style for the Nov 20 read swap. Drafts only: Derek adds ads to campaigns himself.

| File | Words | Cat (rarity) | Trouble | Claim check |
|---|---|---|---|---|
| Ad_R01_HelpMe | HELP ME! / SAVE STUCK CATS | Fairy Cat (Legendary) | in the Alley cardboard box | rescues free stuck cats (Rescue.luau); the box is an Alley prop, not a rescue trap |
| Ad_R02_SaveMe | SAVE ME! / RESCUE CATS IN TREES | Ninja Cat (Legendary) | on the Park rescue tree branch | tree rescues (Rescue.kind "tree") |
| Ad_R03_TakeMeHome | TAKE ME HOME! / GIVE A CAT A HOME | Astro Cat (Mythical) | in a trash bin | bin rescues; rescued cats join your cafe |

Each is 1920x1080 and 1200x1200. No Secret cats, no "free", no wooden crate, no prices or odds. `phone-check.png` shows all six at phone size (320 and 150 px wide); `sheet.png` shows them big.

Sources: `src/ads_rescue.py` (layout; imports `ads.py` from `../store-and-ads/ads-women-2026-11-12/src/`, with FA_EV and EV_FONTS pointing at `../store-and-ads/update-2026-11-12`). Cut-outs by `src/cut2.py` with the bpy venv:

    cut2.py cut/box_cat.png 1400 "CatCafe_Alley_CardboardBox@0,0,0,0,1.15;CatCafe_Cat_Blossom@0,0.1,0.55,0,1.3"
    cut2.py cut/tree_cat.png 1400 "CatCafe_Park_RescueTree@0,0,0,0,1;CatCafe_Cat_Void@2.75,0,4.35,-10,1.7"
    cut2.py cut/bin_astro.png 1400 "CatCafe_Alley_TrashBin@0,0,0,0,1;CatCafe_Cat_Aurora@0,0.42,1.9,0,1.3"
(CUT_S=48. The cats are scaled up 1.3 to 1.7 so the face reads on a phone.)
