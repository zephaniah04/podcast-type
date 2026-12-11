#!/bin/bash
# usage: run_all.sh R02 R03 ...  -> plan, faces, base, mix, overlay render
cd /d/dd-reels
for r in "$@"; do
  py plans.py $r >/dev/null && py faces.py $r >/dev/null && py plans.py $r >/dev/null && py base.py $r 2>&1 | tail -1 && py mix.py $r && node render.mjs $r final 2>&1 | tail -1 || echo "FAIL $r"
  bin/ffmpeg.exe -v error -y -i out/${r}_*.mp4 -vf "fps=1/2,scale=270:-1,tile=10x2" -frames:v 1 look/${r}_sheet.jpg
done
