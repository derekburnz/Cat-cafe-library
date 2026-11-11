#!/bin/bash
# Store video cut (#977) from Laptop-Tester's core-loop take, 2026-11-09.
set -e
V=/mnt/project-files/Laptop-Tester/video/core-loop-home-video-2026-11-09.mp4
S=/home/user/Cat-cafe-library/library/Sound-Agent/trailer
FX=$S/sfx
F=/usr/share/fonts/opentype/inter/InterDisplay-Black.otf
OUT=${1:-out.mp4}
cap() { # text start end
  local a="if(lt(t,$2),0,if(lt(t,$2+0.25),(t-$2)/0.25,if(lt(t,$3-0.25),1,if(lt(t,$3),($3-t)/0.25,0))))"
  echo "drawtext=fontfile=$F:text='$1':x=290:y=690:fontsize=84:fontcolor=white:borderw=7:bordercolor=0x3a2412:shadowx=0:shadowy=5:shadowcolor=0x00000088:alpha='$a'"
}
END="if(lt(t,26),0,if(lt(t,26.4),(t-26)/0.4,1))"
VF="[0:v]tpad=stop_mode=clone:stop_duration=0.5,fps=30,format=yuv420p,"
VF+="$(cap 'Catch strays' 6.0 9.6),$(cap 'Run them home' 16.4 19.6),$(cap 'Give them jobs' 23.2 25.9),"
VF+="null[base];color=c=0x2a1a0e:s=1920x1080:r=30:d=2,format=rgba,colorchannelmixer=aa=0.55,fade=t=in:st=0:d=0.4:alpha=1,setpts=PTS+26/TB[dim];[base][dim]overlay=eof_action=pass,"
VF+="drawtext=fontfile=$F:text='CATCH A CAT CAFE':x=(w-text_w)/2:y=(h-text_h)/2-20:fontsize=150:fontcolor=0xFFD45A:borderw=12:bordercolor=0x5a2e10:shadowx=0:shadowy=10:shadowcolor=0x00000099:alpha='$END'[v]"
AF="[1:a]volume=1.0[m];"
AF+="[2:a]volume=0.8,adelay=7000|7000[a2];"   # net swing
AF+="[3:a]volume=0.6,adelay=7400|7400[a3];"   # net smack
AF+="[4:a]volume=0.8,adelay=14600|14600[a4];" # catch sparkle (PURRFECT)
AF+="[5:a]volume=0.6,adelay=14850|14850[a5];" # carry starts
AF+="[6:a]volume=0.5,adelay=19900|19900[a6];" # camp check-in under the arch
AF+="[7:a]volume=0.8,afade=t=in:d=0.4,afade=t=out:st=4.6:d=0.5,adelay=22900|22900[a7];" # cafe bed
AF+="[m][a2][a3][a4][a5][a6][a7]amix=inputs=7:normalize=0:duration=first,alimiter=limit=0.89[a]"
ffmpeg -v error -y -i "$V" -i "$S/CatCafe_Trailer_Music_28s.wav" \
  -i "$FX/CatCafe_Sfx_NetSwing.wav" -i "$FX/CatCafe_Sfx_NetSmack.wav" -i "$FX/CatCafe_Sfx_CatchSparkle.wav" \
  -i "$FX/CatCafe_Sfx_CatPickUp.wav" -i "$FX/CatCafe_Sfx_CampCheckIn.wav" -i "$FX/CatCafe_Trailer_CafeBed_8s.wav" \
  -filter_complex "$VF;$AF" -map "[v]" -map "[a]" -t 28 \
  -c:v libx264 -preset slow -crf 18 -profile:v high -pix_fmt yuv420p -movflags +faststart \
  -c:a aac -b:a 192k -ar 48000 "$OUT"
