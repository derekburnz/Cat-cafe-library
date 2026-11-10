import os, sys
sys.argv = [sys.argv[0]]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_store.py")).read()
exec(_src.split("def shot_peek")[0])
names = sorted(ASSETS)
print([n for n in names if n.startswith("CatCafe_Cat_Ginger")])
print([n for n in names if "Lawn" in n][:40])
print([n for n in names if "Street" in n or "Town" in n or "Lamp" in n or "Tree" in n][:60])
