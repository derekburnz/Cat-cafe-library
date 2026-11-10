#!/bin/bash
# usage: prevs.sh shot out.png
cd /tmp/claude-0/-home-user/80909d43-a85a-5147-9cb0-32d75b051687/scratchpad/thumb/store
/home/user/.venv-bpy/bin/python render_thumbs.py $1 --preview --samples 16 2>&1 | grep -E "Error|error|Traceback|line [0-9]+|thumb" | grep -v Deprecation | head -12
python3 -c "
from PIL import Image,ImageDraw
a=Image.open('raw/$1_16x9.png').convert('RGB'); d=ImageDraw.Draw(a); w,h=a.size
d.line([(0,int(h*.9)),(w,int(h*.9))],fill=(255,0,0),width=2); d.line([(0,int(h/3)),(w,int(h/3))],fill=(255,255,0),width=1)
a.save('../$2')"
