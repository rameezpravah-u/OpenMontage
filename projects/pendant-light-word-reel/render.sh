#!/bin/bash
# Assemble the final reel from assets/ (run build.py and score.py first). Outputs to renders/.
set -e; cd "$(dirname "$0")"; N=NW-CONTENT-PENDANT-20261214-light-word-10s
ffmpeg -v error -y -i assets/score.wav -af loudnorm=I=-14:TP=-1.5:LRA=7 -ar 44100 assets/mix.wav
ffmpeg -v error -y -i assets/shot1.mp4 -i assets/shot2.mp4 -i assets/shot3.mp4 -i assets/shot4.mp4 -i assets/brand.mp4 -i assets/mix.wav \
  -filter_complex "[3]tpad=stop_mode=clone:stop=1[s4];[4]tpad=stop_mode=clone:stop=1[b];[0][1][2][s4][b]concat=n=5:v=1:a=0,format=yuv420p[v]" \
  -map "[v]" -map 5:a -c:v libx264 -crf 17 -preset slow -c:a aac -b:a 192k -shortest -movflags +faststart renders/$N-9x16.mp4
ffmpeg -v error -y -i renders/$N-9x16.mp4 -vf "crop=1080:1350:0:300" -c:v libx264 -crf 17 -preset slow -c:a copy -movflags +faststart renders/$N-4x5.mp4
ffmpeg -v error -y -ss 1.0 -i renders/$N-9x16.mp4 -frames:v 1 -q:v 2 renders/$N-cover.jpg
echo rendered
