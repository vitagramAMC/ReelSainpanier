#!/bin/bash
# Render one SainPanier Reel in 3 platform versions: body (once, muted) + shared CTA tails + audio.
set -e
cd "$(dirname "$0")/.."
N=$(printf %02d $1)
P=data/reels/v$N.json
mkdir -p out/body out/final videos
CTAF=$(python3 -c "import json;d=json.load(open('$P'));print(round((d['voiceDur']+d['gap'])*30))")
if [ ! -s out/body/v$N.mp4 ]; then
  npx remotion render build Reel out/body/v$N.tmp.mp4 --props=$P --frames=0-$((CTAF-1)) --muted --browser-executable=/usr/bin/google-chrome --log=error --concurrency=2 2>&1 | grep -iv webpack | tail -3
  mv out/body/v$N.tmp.mp4 out/body/v$N.mp4
fi
V2=$(python3 -c "import json;print(1 if json.load(open('$P')).get('v2') else 0)")
for PL in instagram tiktok youtube; do
  if [ "$V2" = 1 ]; then TAIL=out/tails2/tail_$PL.mp4; CTAA=public/audio/cta2_$PL.mp3; else TAIL=out/tails/tail_$PL.mp4; CTAA=public/audio/cta_$PL.mp3; fi
  TD=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $TAIL)
  printf "file '%s'\nfile '%s'\n" "$PWD/out/body/v$N.mp4" "$PWD/$TAIL" > /tmp/concat_$N.txt
  ffmpeg -v error -y -f concat -safe 0 -i /tmp/concat_$N.txt -c copy /tmp/vid_$N.mp4
  BODY=$(python3 -c "print($CTAF/30)")
  ffmpeg -v error -y -i public/audio/v$N.mp3 -i $CTAA -filter_complex "[0]apad=whole_dur=$BODY[a0];[1]apad=whole_dur=$TD[a1];[a0][a1]concat=n=2:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]" -map "[a]" -c:a aac -b:a 192k /tmp/aud_$N.m4a
  ffmpeg -v error -y -i /tmp/vid_$N.mp4 -i /tmp/aud_$N.m4a -map 0:v -map 1:a -c:v copy -c:a copy -shortest videos/sp${N}_$PL.mp4.tmp.mp4
  mv videos/sp${N}_$PL.mp4.tmp.mp4 videos/sp${N}_$PL.mp4
done
echo "OK v$N"
