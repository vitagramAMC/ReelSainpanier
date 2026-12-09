#!/usr/bin/env python3
"""Azure Speech TTS (voix Vivienne). Usage: tts_azure.py OUT.mp3 "texte"  — clé lue dans ~/.secrets/azure.env ou AZ_KEY/AZ_REGION."""
import os, sys, html, urllib.request

def creds():
    k, r = os.environ.get("AZ_KEY"), os.environ.get("AZ_REGION")
    p = os.path.expanduser("~/.secrets/azure.env")
    if (not k or not r) and os.path.exists(p):
        for line in open(p):
            a, _, b = line.strip().partition("=")
            if a == "AZ_KEY": k = k or b
            if a == "AZ_REGION": r = r or b
    if not k or not r:
        sys.exit("AZ_KEY / AZ_REGION manquants")
    return k, r

VOICE = os.environ.get("AZ_VOICE", "fr-FR-VivienneMultilingualNeural")
RATE = os.environ.get("AZ_RATE", "+6%")

def tts(text, out):
    k, r = creds()
    ssml = (f"<speak version='1.0' xml:lang='fr-FR'><voice name='{VOICE}'><lang xml:lang='fr-FR'>"
            f"<prosody rate='{RATE}'>{html.escape(text, quote=False)}</prosody></lang></voice></speak>")
    req = urllib.request.Request(f"https://{r}.tts.speech.microsoft.com/cognitiveservices/v1", data=ssml.encode("utf-8"),
        headers={"Ocp-Apim-Subscription-Key": k, "Content-Type": "application/ssml+xml",
                 "X-Microsoft-OutputFormat": "audio-48khz-192kbitrate-mono-mp3", "User-Agent": "sainpanier"})
    data = urllib.request.urlopen(req, timeout=120).read()
    if len(data) < 2000:
        sys.exit(f"réponse trop courte pour {out}")
    tmp = out + ".tmp"
    open(tmp, "wb").write(data); os.replace(tmp, out)

if __name__ == "__main__":
    tts(sys.argv[2], sys.argv[1]); print("ok", sys.argv[1])
