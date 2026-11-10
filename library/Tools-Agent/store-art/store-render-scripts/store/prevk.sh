#!/bin/sh
tag=$1; shift
../.venv-bpy/bin/python render_store5.py rainbow5 --preview "$@" > k5_$tag.log 2>&1
python3 -c "
from PIL import Image
im=Image.open('raw/rainbow5_16x9.png').convert('RGBA'); bg=Image.new('RGBA',im.size,(120,170,230,255)); bg.alpha_composite(im); bg.convert('RGB').save('test_out/k5_$tag.jpg')"
echo done >> k5_$tag.log
