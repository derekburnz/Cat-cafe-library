#!/bin/sh
tag=$1; shift
../.venv-bpy/bin/python render_store5.py earn5 --preview "$@" > e5_$tag.log 2>&1
python3 -c "
from PIL import Image
im=Image.open('raw/earn5_16x9.png').convert('RGB'); im.save('test_out/e5_$tag.jpg')"
echo done >> e5_$tag.log
