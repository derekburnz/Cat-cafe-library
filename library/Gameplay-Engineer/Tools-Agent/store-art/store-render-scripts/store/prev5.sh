#!/bin/sh
# usage: prev5.sh tag cam=.. look=.. lens=..
tag=$1; shift
../.venv-bpy/bin/python render_store5.py cannon5 --preview "$@" > c5_$tag.log 2>&1
python3 - "$tag" <<'PY'
import sys, json
from PIL import Image, ImageDraw
tag = sys.argv[1]
im = Image.open('raw/cannon5_16x9.png').convert('RGBA')
bg = Image.new('RGBA', im.size, (120, 170, 230, 255)); bg.alpha_composite(im)
p = json.load(open('raw/cannon5_16x9.json'))
d = ImageDraw.Draw(bg)
for k, v in p.items():
    x, y = v[0] * im.width, v[1] * im.height
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 0, 0, 255))
bg.convert('RGB').resize((960, 540)).save(f'test_out/c5_{tag}.jpg')
PY
echo done >> c5_$tag.log
