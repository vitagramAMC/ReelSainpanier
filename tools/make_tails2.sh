#!/bin/bash
# Fins (CTA) du nouveau style : mascotte + voix Azure. Nécessite build/ et data/reels/v39.json (REEL_V2).
cd "$(dirname "$0")/.."
mkdir -p out/tails2
for p in instagram tiktok youtube; do
  python3 -c "
import json
b=json.load(open('data/reels/v39.json'))
d={'voice':'audio/cta2_$p.mp3','voiceDur':0,'gap':0,'platform':'$p','ctaFiles':b['ctaFiles'],'source':'Données : Open Food Facts','segs':[],'caps':[],'v2':True,'env':[],'ctaEnv':b['ctaEnv']}
json.dump(d,open('/tmp/tail2_$p.json','w'),ensure_ascii=False)"
  [ -s out/tails2/tail_$p.mp4 ] || npx remotion render build Reel out/tails2/tail_$p.mp4 --props=/tmp/tail2_$p.json --muted --browser-executable=/usr/bin/google-chrome --log=error --concurrency=2 2>&1 | grep -iv webpack | tail -3
done
