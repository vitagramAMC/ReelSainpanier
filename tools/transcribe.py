import sys, json, os, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
d = sys.argv[1]
for n in sys.argv[2:]:
    src = f"{d}/v{int(n):02d}.mp3"; out = f"{d}/v{int(n):02d}_words.json"
    if os.path.exists(out) or not os.path.exists(src): continue
    raw = subprocess.run(["ffmpeg","-v","error","-i",src,"-ar","16000","-ac","1","-f","f32le","-"],capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.float32)
    segs,_ = m.transcribe(a, language="fr", word_timestamps=True, beam_size=5)
    w = [(round(x.start,2), round(x.end,2), x.word.strip()) for s in segs for x in s.words]
    json.dump(w, open(out,"w"), ensure_ascii=False); print("done", n, flush=True)
