#!/bin/bash
cd /tmp/claude-0/-home-user/80909d43-a85a-5147-9cb0-32d75b051687/scratchpad/thumb/store
PY=/home/user/.venv-bpy/bin/python
T_COOL_CAM=0,8.7,-1.0 T_COOL_LOOK=0,0,0.15 $PY render_thumbs.py cool --samples 96 > ../log_cool.txt 2>&1
T_PACK_CLOSE=1 T_PACK_BOOST=3.2 T_CAM_OFF=1.9,-5.6,0.7 T_LOOK_OFF=-0.45,0,-0.25 T_LENS=35 $PY render_thumbs.py pack --samples 96 > ../log_pack.txt 2>&1
T_CAM=-0.7,-13.4,2.3 T_LOOK=-1.05,-5.2,1.95 $PY render_thumbs.py cafe --samples 96 > ../log_cafe.txt 2>&1
echo done
