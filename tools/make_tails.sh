#!/bin/bash
# Render the 3 shared platform endings (out/tails/tail_*.mp4). Needs the bundle in build/.
cd "$(dirname "$0")/.."
mkdir -p out/tails
for p in instagram tiktok youtube; do
  python3 -c "
import json
base=json.load(open('data/reels/v01.json'))
d={'voice':'audio/cta_$p.mp3','voiceDur':0,'gap':0,'platform':'$p','ctaFiles':base['ctaFiles'],'source':'Données : Open Food Facts','segs':[],'caps':[]}
json.dump(d,open('/tmp/tail_$p.json','w'),ensure_ascii=False)"
  [ -s out/tails/tail_$p.mp4 ] || npx remotion render build Reel out/tails/tail_$p.mp4 --props=/tmp/tail_$p.json --muted --browser-executable=/usr/bin/google-chrome --log=error --concurrency=2
done
