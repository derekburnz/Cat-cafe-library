import os, sys, re
sys.argv = [sys.argv[0]]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_store.py")).read()
exec(_src.split("def shot_peek")[0])
names = sorted(ASSETS)
for pat in ("Furniture_", "NPC_", "Decor_", "Menu_", "Prop_", "Cafe_", "Interior", "Tier"):
    m = [n.replace("CatCafe_", "") for n in names if pat in n and not n.startswith("CatCafe_Accessory") and not n.startswith("CatCafe_Alley")]
    print(pat, len(m), " ".join(m[:80]))
