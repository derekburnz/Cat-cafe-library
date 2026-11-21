#!/usr/bin/env bash
# Page video cut (#5285 B1, Growth-Agent's page-video-plan.md): about 20 s, 1920x1080, 30 fps, H.264, no voice.
# Usage: ./cut.sh RAW_DIR [MUSIC_FILE]
#   RAW_DIR holds Sync's raw takes: hook.mp4 catch.mp4 coats.mp4 cafe.mp4 wide.mp4 close.mp4
#   Set each take's start (seconds into the raw) below, after watching the raw. MUSIC_FILE is one of our own tracks;
#   without it the video is silent (the page autoplays muted for most people).
# Out: page-video.mp4 next to this script, or OUT=path. Runs in Git Bash on Windows too: awk does the sums (no bc)
# and the temp folder is made next to the output, so Windows ffmpeg can read the concat list (WORK_ROOT to change it).
set -euo pipefail
RAW=${1:?raw folder}
MUSIC=${2:-}
HERE=$(cd "$(dirname "$0")" && pwd)
FONT=${FONT:-/mnt/project-files/Model-Agent/social-covers-2026-11-19/src/FredokaOne-Regular.ttf}
BROWN=0x4A2E1E
OUT=${OUT:-$HERE/page-video.mp4}
# both absolute: ffmpeg reads concat entries relative to the list's own folder, so a relative OUT would break them
mkdir -p "$(dirname "$OUT")"
OUT=$(cd "$(dirname "$OUT")" && pwd)/$(basename "$OUT")
WORK=$(mktemp -d "${WORK_ROOT:-$(dirname "$OUT")}/cut-work.XXXXXX")
WORK=$(cd "$WORK" && pwd)
# the concat list holds paths ffmpeg reads itself, so on Git Bash they are written as C:/... (cygpath -m)
LISTDIR=$WORK
if command -v cygpath > /dev/null; then LISTDIR=$(cygpath -m "$WORK"); fi
sub() { awk -v a="$1" -v b="$2" 'BEGIN { printf "%.3f", a - b }'; }
# take  start  length  text (empty: none)  size
SHOTS=(
  "hook  2 2.0 Catch cats. Run your cafe.|96"
  "catch 2 4.0 Catch rare cats|72"
  "coats 2 4.0 |72"
  "cafe  2 5.0 Grow your cafe|72"
  "wide  2 3.0 New areas to explore|72"
  "close 2 2.0 Catch a Cat Cafe|96"
)
i=0
LIST="$WORK/list.txt"
: > "$LIST"
for shot in "${SHOTS[@]}"; do
  read -r take start len rest <<< "$shot"
  text=${rest%|*}
  size=${rest##*|}
  vf="scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,format=yuv420p"
  if [ -n "${text// /}" ]; then
    # the cocoa brown box behind the words, as on the social overlays
    esc=${text//:/\\:}
    esc=${esc//\'/\\\'}
    vf="$vf,drawtext=fontfile=$FONT:text='$esc':fontsize=$size:fontcolor=white:box=1:boxcolor=$BROWN@0.92:boxborderw=28:x=(w-text_w)/2:y=(h-text_h)/2"
  fi
  # fade in the first shot from nothing would hide the hook, so only the last shot fades out
  if [ "$take" = close ]; then
    vf="$vf,fade=t=out:st=$(sub "$len" 0.4):d=0.4"
  fi
  ffmpeg -loglevel error -y -ss "$start" -t "$len" -i "$RAW/$take.mp4" -an -vf "$vf" -c:v libx264 -preset medium -crf 18 "$WORK/$i.mp4"
  echo "file '$LISTDIR/$i.mp4'" >> "$LIST"
  i=$((i + 1))
done
ffmpeg -loglevel error -y -f concat -safe 0 -i "$LIST" -c copy "$WORK/video.mp4"
if [ -n "$MUSIC" ]; then
  total=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$WORK/video.mp4")
  ffmpeg -loglevel error -y -i "$WORK/video.mp4" -i "$MUSIC" -filter_complex "[1:a]volume=0.5,afade=t=out:st=$(sub "$total" 1):d=1[a]" -map 0:v -map "[a]" -shortest -c:v copy -c:a aac -b:a 160k -movflags +faststart "$OUT"
else
  ffmpeg -loglevel error -y -i "$WORK/video.mp4" -c copy -movflags +faststart "$OUT"
fi
rm -rf "$WORK"
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate,codec_name -of compact "$OUT"
