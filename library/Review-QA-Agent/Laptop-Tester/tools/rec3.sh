#!/bin/bash
# rec.sh NAME SECONDS : record the Studio game viewport, 16:9 crop, 1920x1080 30 fps
cd "/c/Users/Derek/Downloads/catch a cat cafe/recordings"
"/c/Users/Derek/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.0.2-full_build/bin/ffmpeg.exe" -y -loglevel error -f gdigrab -draw_mouse 0 -framerate 30 -t "$2" -i "title=C:\Users\Derek\Documents\cat-cafe-dev-d861bf13.rbxl - Roblox Studio" -vf "crop=1898:1068:3:144,scale=1920:1080:flags=lanczos" -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p "$1.mp4"
ls -la "$1.mp4"
