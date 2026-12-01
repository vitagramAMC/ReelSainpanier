#!/bin/bash
cd "$(dirname "$0")/.."
for n in "$@"; do
  N=$(printf %02d $n)
  [ -s videos/sp${N}_youtube.mp4 ] && continue
  while [ ! -f public/audio/v${N}_words.json ]; do sleep 10; done
  python3 tools/build_reel.py $n || { echo "BUILD FAIL $n"; continue; }
  tools/render_video.sh $n || echo "RENDER FAIL $n"
  echo "$(date +%T) done $n"
done
echo ALLDONE
