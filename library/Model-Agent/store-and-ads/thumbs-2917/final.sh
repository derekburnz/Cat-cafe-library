#!/bin/bash
cd /tmp/claude-0/-home-user/80909d43-a85a-5147-9cb0-32d75b051687/scratchpad/thumb/store
PY=/home/user/.venv-bpy/bin/python
$PY render_thumbs.py alley --samples 96 > ../log_alley.txt 2>&1
T6_CAM_DZ=-0.3 T_COOL_FRAC=0.7 $PY render_thumbs.py cool --samples 96 > ../log_cool.txt 2>&1
T_PACK_BOOST=2.6 T_CAM_OFF=2.9,-12.8,0.9 T_LOOK_OFF=0.4,0,0.2 $PY render_thumbs.py pack --samples 96 > ../log_pack.txt 2>&1
T_CAM=-0.5,-15.2,2.6 T_LOOK=-1.0,-5.2,2.05 $PY render_thumbs.py cafe --samples 96 > ../log_cafe.txt 2>&1
echo done
