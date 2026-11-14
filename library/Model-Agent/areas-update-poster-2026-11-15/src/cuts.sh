cd /tmp/claude-0/-home-user/a4f71671-9dc8-5695-92a1-30a7f3b86c31/scratchpad/ads14/src
for m in Blizzard WhiteTiger Water Coaster DragonKnight Queen; do
  CUT_S=32 CUT_W=1.0 nice -n 10 /tmp/claude-0/-home-user/a4f71671-9dc8-5695-92a1-30a7f3b86c31/scratchpad/venv-bpy/bin/python cut3.py /tmp/claude-0/-home-user/a4f71671-9dc8-5695-92a1-30a7f3b86c31/scratchpad/poster/cat_$m.png 900 "CatCafe_Cat_$m@0,0,0,0,1" > /tmp/claude-0/-home-user/a4f71671-9dc8-5695-92a1-30a7f3b86c31/scratchpad/poster/cut_$m.log 2>&1
done
for m in Camp_Snowy_FusionObservatory Camp_WaterPark_TicketBooth Camp_Castle_DragonKeep Snowy_Gate WaterPark_Gate Castle_Gate; do
  CUT_S=32 CUT_W=1.2 nice -n 10 /tmp/claude-0/-home-user/a4f71671-9dc8-5695-92a1-30a7f3b86c31/scratchpad/venv-bpy/bin/python cut3.py /tmp/claude-0/-home-user/a4f71671-9dc8-5695-92a1-30a7f3b86c31/scratchpad/poster/lm_$m.png 1100 "CatCafe_$m@0,0,0,0,1" > /tmp/claude-0/-home-user/a4f71671-9dc8-5695-92a1-30a7f3b86c31/scratchpad/poster/cut_$m.log 2>&1
done
echo DONE
