"""Publishing calendar for the 50 SainPanier Reels -> publish/plan.json (read by the scheduled task)."""
import json, re, sys, os, datetime as dt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "data"))
import scripts50 as s50
sys.path.insert(0, os.path.join(ROOT, "tools"))
from build_reel import pretty

RAW = "https://raw.githubusercontent.com/vitagramAMC/ReelSainpanier/main/videos"
GUIDE = "https://vitagramamc.github.io/ReelSainpanier/"
CH = {"instagram": "6b0d8edb8541f09ecbf6eed4", "tiktok": "6b0d96fc8541f09ecbf788e0", "youtube": "6b0d9a218541f09ecbf7a5c2"}
SLOT = {0: "18:30", 1: "12:30", 2: "18:30", 3: "12:30", 4: "18:30"}  # Mon..Fri


def slots(start, n):
    d = start
    out = []
    while len(out) < n:
        if d.weekday() < 5:
            out.append(f"{d.isoformat()}T{SLOT[d.weekday()]}:00+01:00")
        d += dt.timedelta(days=1)
    return out


def clean(t):
    return re.sub(r"\s*\(.*?\)", "", t).strip()


def sentence(t):
    t = t.lower()
    t = t[0].upper() + t[1:]
    for a, b in [("nutri-score", "Nutri-Score"), ("nova", "NOVA"), ("oms", "OMS"), ("l'europe", "l'Europe"), ("bmj", "BMJ")]:
        t = re.sub("(?i)" + a, b, t)
    t = re.sub(r"Nutri-Score ([a-e])\b", lambda m: "Nutri-Score " + m.group(1).upper(), t)
    return t


def cat(p):
    p = p.lower()
    for k, v in [("eau", "eau"), ("thé", "thé"), ("tea", "thé"), ("céréales", "petitdéjeuner"), ("chocapic", "petitdéjeuner"),
                 ("trésor", "petitdéjeuner"), ("special k", "petitdéjeuner"), ("cruesli", "petitdéjeuner"), ("yaourt", "yaourt"),
                 ("danonino", "goûterenfant"), ("filous", "goûterenfant"), ("actimel", "yaourt"), ("activia", "yaourt"),
                 ("danette", "dessert"), ("coca", "soda"), ("fanta", "soda"), ("orangina", "soda"), ("red bull", "boissonénergisante"),
                 ("monster", "boissonénergisante"), ("capri", "jus"), ("chips", "apéro"), ("cheetos", "apéro"), ("cacahuètes", "apéro"),
                 ("fromage", "fromage"), ("kiri", "fromage"), ("babybel", "fromage"), ("vache", "fromage"), ("jambon", "charcuterie")]:
        if k in p: return v
    return "nutrition"


# Vidéos 39 à 50 : nouveau style (voix Azure), publiées le week-end à 11 h (déc. 2026 - janv. 2027).
VT = json.load(open(os.path.join(ROOT, "data", "voice_texts.json")))
WEEKEND = {n: f"{d}T11:00:00+01:00" for n, d in zip(range(39, 51), [
    "2026-12-12", "2026-12-13", "2026-12-19", "2026-12-20", "2026-12-26", "2026-12-27",
    "2027-01-02", "2027-01-03", "2027-01-09", "2027-01-10", "2027-01-16", "2027-01-17"])}


HEALTH_SRC = {39: "étude NutriNet-Santé (BMJ, 2023)", 40: "EFSA (2019)", 41: "Santé publique France", 42: "étude NutriNet-Santé (BMJ, 2022)",
              43: "OMS (2015)", 44: "OMS (2015)", 45: "Anses", 46: "OMS (2015)", 47: "synthèse publiée dans le BMJ (2024)",
              49: "OMS (2023)", 50: "OMS (2015)"}


def main(out_path=None):
    start = dt.date(2026, 12, 3)  # video 2; video 1 went out on 1 Dec
    sl = slots(start, 49)
    entries = []
    for d in s50.S:
        n = d["n"]
        prod = clean(d["produit"])
        hook = sentence(d["ecran"])
        q = d["quiz"].split("→")[0].strip()
        if not q.endswith("?"): q += " ?"
        voix = VT.get(str(n), d["voix"]) if n in WEEKEND else d["voix"]
        first = re.match(r".+?[.?!](?=\s|$)", voix).group(0)
        first = pretty(first).replace("…", "…")
        alt = clean(d["alternative"])
        altlab = "Le bon réflexe" if "eau " in d["produit"].lower() or "série eau" in d["produit"].lower() else "L'alternative"
        c = cat(d["produit"])
        tags = "#sainpanier #mangersain #étiquettes #nutrition" + ("" if c == "nutrition" else f" #{c}")
        src = f" ({d['sources'][0]})" if len(d["sources"]) == 1 else ""
        if n in HEALTH_SRC: src += f". Santé : {HEALTH_SRC[n]}"
        datal = "Données et photo : Open Food Facts (CC BY-SA)" if n in WEEKEND else "Données : étiquette et Open Food Facts"
        named = any(w.lower() in first.lower() for w in re.findall(r"[\w'’-]{4,}", prod))
        head = first if named else f"{prod} : {first}"
        if len(head) > 110: head = prod if prod.lower().startswith("le pire") else f"{prod} : {hook}"
        if n in WEEKEND:
            from scenes import HOOK2
            head = f"{prod} : {sentence(HOOK2[n]['hook2'])}" if not prod.lower().startswith("le pire") else f"{prod} : {sentence(HOOK2[n]['hook2'])}"
            if n == 48: head = sentence(HOOK2[n]['hook2'])
        ig = (f"{head}\n\nQuiz : {q} Réponds en commentaire 👇\n\n{altlab} : {alt}.\n\n"
              f"💬 Écris-moi un commentaire et je t'envoie en DM mon guide gratuit pour décrypter n'importe quelle étiquette.\n\n"
              f"{datal}{src}.\n\n{tags}")
        tt = (f"{head}{'' if head[-1] in '.?!…' else '.'} Quiz : {q} 👇 {altlab} : {alt}. Mon guide gratuit pour décrypter les étiquettes : lien en bio. "
              f"{'Données et photo : Open Food Facts (CC BY-SA)' + src if n in WEEKEND else 'Données : Open Food Facts'}. {tags}")
        title = head.rstrip(".") if len(head) <= 88 else (prod if prod.lower().startswith("le pire") else f"{prod} : {hook}")
        if len(title) > 88: title = title[:85].rstrip() + "…"
        yt_title = title + " #shorts"
        yt = (f"{head}\n\nQuiz : {q}\n\n{altlab} : {alt}.\n\n"
              f"Mon guide gratuit pour décrypter n'importe quelle étiquette : {GUIDE}\n\n"
              f"{datal}{src}.\n#shorts #sainpanier #mangersain #étiquettes")
        due = "2026-12-01T17:30:00+01:00" if n == 1 else WEEKEND.get(n) or sl[n - 2]
        N = f"{n:02d}"
        vid = {"instagram": f"{RAW}/sp{N}_instagram.mp4", "tiktok": f"{RAW}/sp{N}_tiktok.mp4", "youtube": f"{RAW}/sp{N}_youtube.mp4"}
        if n == 1:
            vid = {p: f"{RAW}/sp01_kinder_{p}.mp4" for p in CH}
        entries.append({
            "n": n, "produit": prod, "hook_type": "Maladie + rayon flouté" if n in WEEKEND else d["accroche"], "dueAt": due,
            "status": "published" if n == 1 else "planned",
            "posts": {
                "instagram": {"channelId": CH["instagram"], "video": vid["instagram"], "text": ig,
                              "metadata": {"instagram": {"type": "reel", "shouldShareToFeed": True}}},
                "tiktok": {"channelId": CH["tiktok"], "video": vid["tiktok"], "text": tt,
                           "metadata": {"tiktok": {"isAiGenerated": True}}},
                "youtube": {"channelId": CH["youtube"], "video": vid["youtube"], "text": yt,
                            "metadata": {"youtube": {"type": "short", "title": yt_title, "categoryId": "27", "madeForKids": False, "privacy": "public"}}},
            }})
    os.makedirs(os.path.join(ROOT, "publish"), exist_ok=True)
    json.dump({"organizationId": "6b0d8c14de854af142aaa6f3", "timezone": "Europe/Paris", "entries": entries},
              open(out_path or os.path.join(ROOT, "publish", "plan.json"), "w"), ensure_ascii=False, indent=1)
    for e in entries[:4] + entries[-2:]:
        print(e["n"], e["dueAt"], e["posts"]["youtube"]["metadata"]["youtube"]["title"])


if __name__ == "__main__":
    main()
