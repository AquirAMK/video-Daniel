# Sound und Mastering

## Musikbett

- Ruhig, hochwertig, mit klarem Puls (Hip-Hop/R&B-Instrumental, Lo-fi, Ambient-Beat).
  **Lizenz klären**, bevor das Video veröffentlicht wird.
- Takt-Raster bestimmen:
  `python3 scripts/music_analyze.py musik.mp3 beats.json` → Tempo, Downbeats, Energie pro Takt.
  Benötigt `pip install librosa soundfile scipy numpy`.
  **Taktphase prüfen:** Die „1“ wird aus Bass-Kick und Harmoniewechseln geschätzt. Bei Tracks
  mit wenig Harmonik kann sie um einen Schlag daneben liegen – den Downbeat am Bettanfang anhören,
  bei Bedarf `downbeat_phase` in `beats.json` korrigieren und `downbeats` neu ableiten.
- Bett schneiden, Video startet auf einer „1“, optionaler phrasengenauer Sprung ins Outro, damit
  der Schlussschlag direkt nach dem letzten Wort liegt:
  `python3 scripts/make_bgm.py musik.wav beats.json assets/music/bgm.wav grid.json --start-bar 6 --length 60.5 [--jump-from 24 --jump-to 96 --hit-bar 101]`
  `grid.json` enthält die Downbeats in Video-Zeit → Szenenwechsel und Flashes darauf legen.
- Einbinden: `<audio id="bgm" src="assets/music/bgm.wav" data-start="0" data-duration="…" data-volume="0.16">`
- Unter die Stimme ducken mit dem Carve aus `/hyperframes-audio`
  (`carve.mjs --comp index.html --bed bgm --voice aroll`, Stärke 0.8).
- Ziel: Musik deutlich hörbar in Pausen, aber 18–24 dB unter der Sprache. Lieber zu leise als zu laut.

## Soundeffekte (dezent!)

| Moment | Effekt | Pegel |
|---|---|---|
| Gold-Flash / Szenenwechsel | weicher Whoosh oder Riser in den Schnitt | leise, −18…−24 dB unter Stimme |
| Kachel- oder Karten-Einblendung | **soft pop** (tiefpassgefiltert, 4,5 kHz, ohne Vorlauf) | sehr leise, je Element einmal |
| Mehrere gleiche Elemente | Pop leicht variieren (+2 Halbtöne, Panorama ±0,4) | – |
| Endkarte | Schlussschlag der Musik reicht, kein extra Effekt | – |

- SFX-Dateien vorab trimmen: Datei muss **mit dem Transienten beginnen** (Vorlauf abschneiden),
  sonst kommt der Sound zu spät.
- Kein „Ding“, kein Glockenton, kein Cartoon-Sound. Lieber weglassen als zu laut.
- Quellen: `/media-use` (resolve SFX) oder eigene Synthese mit numpy/scipy.

## Mastering (immer nach dem Render)

`scripts/finish.sh render.mp4 final.mp4`

- Limiter mit 4× Oversampling (Decke −2,3 dBFS), Verstärkung iterativ bis **−14 LUFS integriert**,
  True Peak ≤ −1,5 dBTP.
- 30-ms-Fade-in gegen AAC-Überschwinger am Start.
- Kein `loudnorm` allein (kippt in den dynamischen Modus), keine Bus-Kompression.
- Video: H.264 CRF 16 (1080p) bzw. CRF 15 High@5.2 (4K60), AAC 256 kbit/s, BT.709, faststart.
- Optional `FG=matte.mov` für einen Freisteller-Overlay am Anfang (nur, wenn Text hinter dem
  Sprecher ausdrücklich gewünscht ist).
