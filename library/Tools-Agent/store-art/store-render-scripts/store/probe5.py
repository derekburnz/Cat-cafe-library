import os, sys
sys.argv = [sys.argv[0]]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_store.py")).read()
exec(_src.split("def shot_peek")[0])
names = sorted(ASSETS)
import re
for pat in ("Square_", "Plot_", "Town_", "Lamp", "Tree", "Bench", "Cafe_", "Shell", "Facade", "Building", "Awning", "Path", "Fence", "Lawn_"):
    m = [n for n in names if re.search(pat, n)]
    print(pat, len(m), m[:40])
