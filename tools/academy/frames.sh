#!/bin/bash
# Usage: frames.sh <video.mp4> <outdir>
# Writes contact sheets (4x3 grid) of scene-change frames, each frame stamped with its mm:ss timestamp,
# plus frames.txt listing the timestamps. Also samples one frame every 15 s so slow builds aren't missed.
set -euo pipefail
v="$1"; out="$2"; mkdir -p "$out"
font=/System/Library/Fonts/Supplemental/Arial.ttf
ffmpeg -hide_banner -loglevel error -y -i "$v" -vf \
  "select='gt(scene,0.22)+eq(n,0)+not(mod(t-prev_selected_t+0.0001,15)<0.04)*gte(t-prev_selected_t,15)',scale=480:-2,\
drawtext=fontfile=$font:text='%{pts\:gmtime\:0\:%M\\\\\:%S}':x=8:y=8:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.7,\
tile=4x3:padding=4:color=white" -vsync vfr "$out/sheet_%02d.jpg"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$v" > "$out/duration.txt"
ls "$out"/sheet_*.jpg | wc -l | tr -d ' '
