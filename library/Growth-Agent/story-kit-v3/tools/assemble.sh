#!/bin/bash
# assemble.sh <slug> <tail.mp4> <tail_start> <tail_dur> <out.mp4>
# kit render (finish.py --no-music) + real gameplay tail + J1 icon Play Now end card + ducked house music
set -e
SLUG=$1; R=$2; SS=$3; TD=$4; OUT=$5
W=/tmp/rs/asm_$SLUG; mkdir -p $W; cd /tmp/rs
python3 tools/finish.py $SLUG --no-music 2>&1 | tail -1
cd $W
cp /mnt/project-files/Growth-Agent/story-kit-v3/trait_reroll/out/endcard.png endcard.png
ffmpeg -y -loglevel error -ss $SS -t $TD -i "$R" -an -vf "crop=1080:1800:0:60,scale=1080:1920,fps=30,format=yuv420p" -c:v libx264 -crf 16 tail.mp4
ffmpeg -y -loglevel error -loop 1 -t 2.5 -i endcard.png -vf "fps=30,format=yuv420p,fade=t=in:st=0:d=0.25" -c:v libx264 -crf 16 end.mp4
ffmpeg -y -loglevel error -i /tmp/rs/videos/$SLUG/out/final.mp4 -an -c:v libx264 -crf 16 -r 30 main.mp4
printf "file 'main.mp4'\nfile 'tail.mp4'\nfile 'end.mp4'\n" > l.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -c copy v.mp4
T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 v.mp4)
M=/tmp/rs/music/CatCafe_Music_JukeboxBakeryBounce.ogg
ffmpeg -y -loglevel error -i v.mp4 -i /tmp/rs/videos/$SLUG/audio/mix.m4a -i $M -filter_complex "[1:a]apad,atrim=0:$T,asplit=2[vo][sc];[2:a]atempo=0.9,atrim=0:$T,volume=0.55[m0];[m0][sc]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=300[md];[md]afade=t=out:st=$(python3 -c "print($T-1.0)"):d=1.0[mf];[vo][mf]amix=inputs=2:normalize=0,alimiter=limit=0.9[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart -t $T "$OUT"
echo "total $T -> $OUT"
