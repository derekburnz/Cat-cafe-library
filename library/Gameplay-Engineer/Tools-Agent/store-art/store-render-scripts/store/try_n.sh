#!/bin/bash
# try_n.sh "<head pose>" "<armR pose>" tag
cd "$(dirname "$0")"
sed -i "s/\"Head\": ([-0-9, ]*), \"ArmR\": ([-0-9, ]*), \"ArmL\": (-165, 0, -12)/\"Head\": ($1), \"ArmR\": ($2), \"ArmL\": (-165, 0, -12)/" render_store4.py
grep -o '"Head": ([-0-9, ]*), "ArmR": ([-0-9, ]*)' render_store4.py | head -1
timeout 300 ../.venv-bpy/bin/python render_store4.py catchp --samples 12 --preview > try.log 2>&1
python3 - "$3" <<'PY'
import json, sys
from PIL import Image
im=Image.open("raw/catchp_16x9.png").convert("RGBA")
bg=Image.new("RGBA",im.size,(120,180,240,255)); bg.alpha_composite(im)
p=json.load(open("raw/catchp_16x9.json"))["player_head"]
x,y=int(p[0]*960),int(p[1]*540)
bg.crop((x-110,y-110,x+110,y+110)).resize((440,440)).convert("RGB").save(f"test_out/n_{sys.argv[1]}.png")
PY
