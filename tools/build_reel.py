"""Build Remotion props (data/reels/vNN.json) for one video from:
- the narration text (data/voice_texts.json, or scripts50.voix + astuce),
- the word timings of the generated voice (public/audio/vNN_words.json),
- the scene plan (data/scenes.py: SCENES[n]).
Anchors in the scene plan are substrings of the narration; their time is found by
aligning the narration words with the transcribed words."""
import json, re, sys, unicodedata, difflib, subprocess, os
from text_to_num import alpha2digit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "data"))
import scripts50  # noqa
from scenes import SCENES, TIPS  # noqa

CTA = {
    "instagram": {"file": "audio/cta_instagram.mp3", "dur": 7.39},
    "tiktok": {"file": "audio/cta_tiktok.mp3", "dur": 5.72},
    "youtube": {"file": "audio/cta_youtube.mp3", "dur": 5.96},
}
CTA_CAPS = {}
if os.environ.get("REEL_V2"):  # nouveau style
    CTA_CAPS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "cta2_caps.json")))  # nouveau style : voix Azure Vivienne aussi pour la fin
    CTA = {p: {"file": f"audio/cta2_{p}.mp3", "dur": float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public", "audio", f"cta2_{p}.mp3")], capture_output=True, text=True).stdout or 0)} for p in ("instagram", "tiktok", "youtube")}


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", w)


def tokens_with_pos(text):
    return [(m.start(), m.group()) for m in re.finditer(r"[\w'’\-]+", text)]


def voice_text(n):
    vt = json.load(open(os.path.join(ROOT, "data", "voice_texts.json")))
    return vt[str(n)]


def align(text, words):
    toks = tokens_with_pos(text)
    # split elisions so "l'huile" -> "l", "huile" like whisper
    S, Spos = [], []
    for pos, t in toks:
        parts = re.split(r"['’\-]", t)
        off = 0
        for p in parts:
            if p:
                S.append(norm(p)); Spos.append(pos + t.find(p, off))
            off += len(p) + 1
    W = []
    for st, en, w in words:
        for p in re.split(r"['’\-\s]", w):
            if norm(p):
                W.append((norm(p), st))
    sm = difflib.SequenceMatcher(None, S, [w for w, _ in W], autojunk=False)
    t = [None] * len(S)
    for a, b, size in sm.get_matching_blocks():
        for k in range(size):
            t[a + k] = W[b + k][1]
    known = [i for i, v in enumerate(t) if v is not None]
    end = words[-1][1] if words else 0
    for i in range(len(S)):
        if t[i] is None:
            prev = max([k for k in known if k < i], default=None)
            nxt = min([k for k in known if k > i], default=None)
            if prev is None and nxt is None: t[i] = 0
            elif prev is None: t[i] = t[nxt]
            elif nxt is None: t[i] = t[prev] + 0.3 * (i - prev)
            else: t[i] = t[prev] + (t[nxt] - t[prev]) * (i - prev) / (nxt - prev)
    t = [min(x, end) for x in t]
    return Spos, t


class Timer:
    def __init__(self, text, words):
        self.text = text
        self.low = text.lower()
        self.pos, self.t = align(text, words)
        self.cursor = 0

    def time_at_char(self, c):
        best = 0
        for i, p in enumerate(self.pos):
            if p <= c: best = i
            else: break
        # first token at or after c
        for i, p in enumerate(self.pos):
            if p >= c: return round(self.t[i], 2)
        return round(self.t[best], 2)

    def find(self, anchor, move=True, start=None):
        a = anchor.lower()
        c0 = self.cursor if start is None else start
        c = self.low.find(a, c0)
        if c < 0:
            c = self.low.find(a)
            if c < 0:
                raise ValueError(f"anchor not found: {anchor!r}")
        if move: self.cursor = c
        return self.time_at_char(c), c


def captions(text, tm):
    # chunks of <= 7 words, cut at punctuation
    chunks = []
    for m in re.finditer(r"[^.?!:;…]+[.?!:;…]*", text):
        sent = m.group().strip()
        if not sent: continue
        start = m.start() + (len(m.group()) - len(m.group().lstrip()))
        parts = re.split(r"(?<=,)\s+", sent)
        cur, cur_start, off = [], start, start
        for p in parts:
            pw = p.split()
            if cur and len(cur) + len(pw) > 7:
                chunks.append((cur_start, " ".join(cur))); cur = []; cur_start = off
            if not cur: cur_start = off
            cur += pw
            while len(cur) > 8:
                chunks.append((cur_start, " ".join(cur[:6])))
                rest = " ".join(cur[6:]); cur_start = text.find(rest.split()[0], cur_start + 1); cur = cur[6:]
            off = text.find(p, off) + len(p) + 1
        if cur: chunks.append((cur_start, " ".join(cur)))
    out = []
    for c, s in chunks:
        out.append([tm.time_at_char(c), pretty(s)])
    out.sort(key=lambda x: x[0])
    return out


def pretty(s):
    s = alpha2digit(s, "fr")
    s = re.sub(r"(\d[\d,]*) pour 100\b(?!\s*(grammes|g\b|millilitres|ml))", r"\1 %", s)
    s = re.sub(r"(\d[\d,]*) (grammes|gramme)\b", r"\1 g", s)
    s = re.sub(r"(\d[\d,]*) (milligrammes|milligramme)\b", r"\1 mg", s)
    s = re.sub(r"(\d[\d,]*) millilitres\b", r"\1 ml", s)
    s = re.sub(r"(\d[\d,]*) centilitres\b", r"\1 cl", s)
    s = s.replace("pour 100 grammes", "pour 100 g").replace("un 5ème", "un cinquième")
    return s


STICKER_RULES = [
    (r"cancer|cancérogène|colorectal", "cancer"),
    (r"maladies? (cardio|coronar)|cardiovasculaire|infarctus|AVC|cœur|tension", "coeur"),
    (r"diabète", "diabete"),
    (r"caries|émail|dents", "dent"),
    (r"surpoids|prise de poids", "poids"),
    (r"nitrite", "nitrite"),
    (r"édulcorant|aspartame|sucralose|acésulfame|stévia", "edulcorant"),
    (r"huile de palme|palmiste", "palme"),
    (r"additif|E\d{3}|émulsifiant|conservateur|colorant|épaississant|exhausteur|carraghénane|phosphate", "additif"),
    (r"ultra-transformé", "ultra"),
    (r"\bsel\b|sodium", "sel"),
    (r"sucre|sirop de glucose|fructose|dextrose|maltodextrine", "sucre"),
    (r"caféine|expresso|café", "cafe"),
    (r"arôme", "arome"),
    (r"cacao|chocolat", "cacao"),
    (r"\blait\b|yaourt|fromage", "lait"),
    (r"farine|blé", "ble"),
    (r"œuf", "oeuf"),
    (r"fruits?|fraises?|pêche|orange|pomme", "fruit"),
]


def stickers(text, tm, start_after=2.0, gap=2.6):
    hits = []
    for pat, icon in STICKER_RULES:
        for m in re.finditer(pat, text, flags=re.I):
            if icon == "sel" and re.search(r"(nitrite|ascorbate|carbonates?|sorbate|glutamate|inosinate)s? de\s*$", text[max(0, m.start() - 16):m.start()], re.I):
                continue
            hits.append((m.start(), icon))
    hits.sort()
    out, last_t, last_icon = [], -99, None
    for c, icon in hits:
        t = tm.time_at_char(c)
        if t < start_after or t - last_t < gap or any(o["icon"] == icon and t - o["t"] < 15 for o in out):
            continue
        out.append({"t": round(t, 2), "icon": icon}); last_t, last_icon = t, icon
    return out


def envelope(mp3, fps=30):
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp3, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.float32)
    hop = 16000 // fps
    n = len(a) // hop
    rms = np.sqrt(np.array([np.mean(a[i * hop:(i + 1) * hop] ** 2) for i in range(n)]) + 1e-9)
    ref = np.percentile(rms, 95) or 1
    v = np.clip((rms / ref - 0.08) / 0.8, 0, 1)
    # light smoothing, keep syllable motion
    v = np.convolve(v, [0.25, 0.5, 0.25], mode="same")
    return [round(float(x), 2) for x in v]


def resolve(spec, tm):
    """spec values: 'at' anchors -> times; nested items with 'at' too."""
    seg = dict(spec)
    seg["t"], c = tm.find(spec["at"]) if spec.get("at") else (0.0, 0)
    seg.pop("at", None)
    sub_cursor = c

    def tfind(anchor):
        nonlocal sub_cursor
        tt, cc = tm.find(anchor, move=False, start=sub_cursor)
        sub_cursor = cc
        return max(tt, seg["t"])

    for key in ("options", "items", "strikes", "stats", "rows"):
        if key in seg:
            res = []
            for k, it in enumerate(seg[key]):
                it = dict(it)
                if isinstance(it.get("at"), str): it["at"] = tfind(it["at"])
                elif "at" not in it: it["at"] = round(seg["t"] + 0.5 + 0.5 * k, 2)
                res.append(it)
            seg[key] = res
    for key in ("extra", "stamp", "card"):
        if key in seg and isinstance(seg[key].get("at"), str):
            seg[key] = dict(seg[key]); seg[key]["at"] = tfind(seg[key]["at"])
    for key in ("wordAt", "ctaAt", "okAt", "warnAt", "novaAt", "subAt", "at2"):
        if isinstance(seg.get(key), str):
            seg[key] = tfind(seg[key])
    if seg["type"] == "cubes":
        seg["at"] = tfind(seg.pop("cubesAt")) if "cubesAt" in seg else seg["t"] + 0.3
    return seg


def build(n):
    text = voice_text(n)
    wfile = os.path.join(ROOT, "public", "audio", f"v{n:02d}_words.json")
    words = json.load(open(wfile))
    tm = Timer(text, words)
    plan = SCENES[n]
    d = [x for x in scripts50.S if x["n"] == n][0]
    tipkey = scripts50.ASTUCE_PAR_VIDEO[n]
    specs = list(plan["scenes"]) + [TIPS[tipkey]]
    segs = []
    for sp in specs:
        segs.append(resolve(sp, tm))
    segs[0]["t"] = 0
    for i in range(1, len(segs)):
        if segs[i]["t"] <= segs[i - 1]["t"] + 0.6:
            raise ValueError(f"v{n}: scene {i} ({segs[i]['type']}) starts too close to previous ({segs[i]['t']} vs {segs[i-1]['t']})")
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                os.path.join(ROOT, "public", "audio", f"v{n:02d}.mp3")], capture_output=True, text=True).stdout)
    caps = captions(text, tm)
    props = {
        "voice": f"audio/v{n:02d}.mp3", "voiceDur": round(dur, 2), "gap": 0.4, "platform": "instagram",
        "ctaFiles": {p: {"file": v["file"], "dur": v["dur"], "caps": CTA_CAPS.get(p, [])} for p, v in CTA.items()},
        "source": plan.get("source") or (f"Source : Open Food Facts · {plan['label']}" if plan.get("label") else f"Source : Open Food Facts · {re.sub(r'\s*\(.*?\)', '', d['produit'])}" + (f" ({d['sources'][0]})" if d["sources"] else "")),
        "segs": segs, "caps": caps,
    }
    if d["sources"] and os.path.exists(os.path.join(ROOT, "public", "products", f"{d['sources'][0]}.jpg")):
        props["photo"] = f"products/{d['sources'][0]}.jpg"
    if d.get("alt_code") and os.path.exists(os.path.join(ROOT, "public", "products", f"{d['alt_code']}.jpg")):
        props["altPhoto"] = f"products/{d['alt_code']}.jpg"
    props["source"] = props["source"].replace("Source : Open Food Facts", "Données et photo : Open Food Facts (CC BY-SA)")
    if os.environ.get("REEL_V2"):
        props["v2"] = True
        props["env"] = envelope(os.path.join(ROOT, "public", "audio", f"v{n:02d}.mp3"))
        props["ctaEnv"] = {p: envelope(os.path.join(ROOT, "public", v["file"])) for p, v in CTA.items()}
        rev = plan.get("reveal")
        props["revealAt"] = tm.find(rev, move=False, start=0)[0] if rev else (segs[1]["t"] - 0.25 if len(segs) > 1 else 2.0)
        props["revealAt"] = round(max(1.2, min(props["revealAt"], segs[1]["t"] - 0.4 if len(segs) > 1 else 6)), 2)
        props["stickers"] = stickers(text, tm, start_after=max(props["revealAt"] + 1.0, segs[1]["t"] if len(segs) > 1 else 0))
        if plan.get("hook2"): props["hookTitle"] = plan["hook2"]
        hookEnd = segs[1]["t"] if len(segs) > 1 else 4
        clips = ["rayons/r7465.mp4", "rayons/r7464.mp4"] if hookEnd > 11 else ["rayons/r7464.mp4", "rayons/r7465.mp4", "rayons/r7467.mp4"] if hookEnd < 5.5 else ["rayons/r7464.mp4", "rayons/r7465.mp4"]
        props["aisleClip"] = clips[n % len(clips)]
        props["revealPill"] = plan.get("pill2") or (segs[0].get("pill") if segs[0]["type"] == "hook" else re.sub(r"\s*\(.*?\)", "", d["produit"]).upper())
    out = os.path.join(ROOT, "data", "reels", f"v{n:02d}.json")
    json.dump(props, open(out, "w"), ensure_ascii=False, indent=1)
    return props


if __name__ == "__main__":
    for a in sys.argv[1:]:
        p = build(int(a))
        print(a, "ok", len(p["segs"]), "scenes", p["voiceDur"], "s")
