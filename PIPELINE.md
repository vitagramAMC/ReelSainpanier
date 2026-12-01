# Pipeline Reels SainPanier

1. Textes : `data/scripts50.py` (voix + astuce) → `data/voice_texts.json` (texte exact envoyé à ElevenLabs, voix Agathe `SptHT9PQ49isQvxFm28t`, modèle `eleven_v4`, 1 prise).
2. Voix : `public/audio/vNN.mp3` → `python3 tools/transcribe.py public/audio NN` (faster-whisper small) → `vNN_words.json`.
3. Scènes : `data/scenes.py` (ancres = passages du texte) → `python3 tools/build_reel.py NN` → `data/reels/vNN.json`.
4. Rendu : `npx remotion bundle --out-dir=build` puis `tools/make_tails.sh` (fins communes) puis `tools/render_all.sh NN...` → `videos/spNN_{instagram,tiktok,youtube}.mp4`.
5. Calendrier : `python3 tools/make_plan.py` → `publish/plan.json` (textes, dates, chaînes Buffer). Une tâche programmée remplit la file Buffer (10 posts max par réseau en offre gratuite).

Chrome : `--browser-executable=/usr/bin/google-chrome`. Fins (CTA) : `public/audio/cta_*.mp3`, réutilisées pour toutes les vidéos.
