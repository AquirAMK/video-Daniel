---
name: premium-clean-stil
description: Hausstil für Talking-Head-Videos im cleanen Premium-Look (aus dem Welcomer-Video). Verwenden, wenn ein Sprecher-Video geschnitten und mit ruhigen, edlen Animationen versehen werden soll – Blur-in-Wörter, zweistufige Captions neben dem Kopf, sich zeichnende Goldlinien, Punch-ins, Gold-Licht-Flash auf dem Schnitt, Statement- und Icon-Szenen, Endkarte, taktgenaue Musik und −14-LUFS-Mastering. Auch für Serien mehrerer Videos, die einheitlich aussehen sollen. Baut auf HyperFrames auf (/hyperframes, /hyperframes-core, /general-video).
---

# Premium-Clean-Stil

Ein Hausstil, kein Einzelprojekt: Jedes Video der Serie bekommt **denselben Look und dieselbe
Bewegungssprache**. Nur Inhalte, Wörter und Timings ändern sich.

Der Stil in einem Satz: **dunkler, warmer Grund, eine Akzentfarbe (Gold), eine fette Schrift in
Versalien, wortgenaue Blur-in-Animationen, Linien, die sich zeichnen – und nie etwas Lautes.**

## Was dieser Stil bewusst NICHT macht

Diese Effekte gehören nicht zum Standard. Nur einbauen, wenn der Nutzer sie für ein bestimmtes
Video ausdrücklich verlangt:

- Text **hinter** dem Sprecher (Freisteller/Matte)
- Pop-ups, Glas-Karten, Chips, UI-/Website-Mockups
- Karten, die auf Händen getrackt werden
- Emojis, bunte Captions, Bounce, Shake, Glitch, Dauer-Untertitelleiste

## Bausteine (alle in `vorlage/index.html` fertig vorhanden)

| Baustein | Wann | Rezept |
|---|---|---|
| **Captions zweistufig** | auf der A-Roll, alle 2–4 s | kleine Einleitung + großes Schlüsselwort, Wort für Wort, neben dem Kopf |
| **Punch-in + Drift** | jeder Schnitt / betonte Wörter | 1.00 → 1.15–1.20 um den Kopf, dazwischen langsamer Drift; nie Stillstand |
| **Gold-Flash** | Wechsel A-Roll ↔ Vollbild-Szene | Glow von einer Bildkante, Peak exakt auf dem Schnitt |
| **Statement** | Kernaussage („von X bis Y“) | A-Roll weich + abgedunkelt, zwei Wörter, verbunden durch gezogene Linie mit Leuchtpunkt |
| **Icon-Flow** | Aufzählung („A, B und C“) | Kacheln poppen auf dem jeweiligen Wort, Bögen zeichnen sich dazwischen, Ringe im Hintergrund |
| **Vollbild-Wort** | ein großes Schlüsselwort | Buchstaben gestaffelt per Blur-in, Kamera-Push 1.00 → 1.05 |
| **Endkarte** | letzte 3–4 s | klein / RIESIG GOLD KURSIV / klein, Goldlinie wächst auf dem Schlussschlag, Kontaktzeile |
| **Invert-Flash** | 1× pro Video, harter Wechsel | 2 Frames Negativ auf dem Schnitt |

Details, Maße und Farben: `references/stil-regeln.md`.
Animations-Code (Helfer und Timings): `references/animations-rezepte.md`.
Musik, SFX und Mastering: `references/sound-und-mastering.md`.

## Workflow pro Video

1. **Rohschnitt** mit `/video-use`: Pausen, Versprecher und Füllwörter raus, Atem und Gestik bleiben.
   Wort-Transkript mit Timestamps erzeugen (ohne ElevenLabs-Key lokal mit faster-whisper;
   Audio per ffmpeg als 16-kHz-Array übergeben). Schnitte auf das Frame-Raster snappen.
   Bleibt ein Wortrest hörbar (z. B. ein „k“), Segmentgrenze um 1–3 Frames verschieben
   (Slip) statt das Audio stummzuschalten.
2. **Edit-Plan** als Tabelle: Satz → Baustein → Wort-Timestamp, plus Punch-ins und Flashes.
   **Vom Nutzer abnehmen lassen, bevor gebaut wird.**
3. **Projekt anlegen:** `vorlage/` in einen neuen HyperFrames-Projektordner kopieren
   (`index.html`, `assets/`), A-Roll als `assets/aroll.mp4` ablegen. Dann `/hyperframes` →
   `/hyperframes-core` für Regeln der Komposition laden.
4. **Bauen:** im `<script>` nur den Block `PLAN` und die Szenen-Startzeiten anpassen; Texte im DOM
   ersetzen. Nicht benötigte Szenen löschen (DOM + Script-Block), weitere durch Kopieren anlegen.
5. **Musik:** Takt-Raster mit `scripts/music_analyze.py`, Bett mit `scripts/make_bgm.py`
   schneiden, Szenenwechsel und Flashes auf Downbeats legen. Lizenz der Musik klären.
6. **Prüfen:** `npx hyperframes check`, `npx hyperframes snapshot --at …` an jedem Szenenwechsel,
   Rechtschreibung und Umlaute prüfen.
7. **Render + Master:** Vorschau 1080p30, Final nach Freigabe (z. B. 4K60 mit
   `scripts/render_4k60.sh`). Danach immer `scripts/finish.sh` (−14 LUFS, True Peak ≤ −1,5 dBTP).

## Serien-Konsistenz

- **Tokens nie pro Video ändern** (Farben, Schrift, Größen, Easing, Dauern). Neue Marke → einmal
  `:root` in der Vorlage anpassen und für die ganze Serie verwenden.
- **Max. 2–3 Übergangsarten pro Video**, in jeder Folge dieselben.
- Ein Wort pro Caption-Block darf kursiv/gold sein, nicht mehr.
- Jede Folge endet mit derselben Endkarten-Choreografie.
- Vorgaben des Projekts haben Vorrang (z. B. Sprache, Format 16:9 oder 9:16, Inhalte aus CLAUDE.md).

## Technik-Hinweise (aus der Praxis)

- HyperFrames-CLI auf eine Version pinnen (z. B. `npx --yes hyperframes@0.8.138`), damit Renders
  reproduzierbar bleiben.
- Alle Tweens seek-sicher: `fromTo` mit `immediateRender:false`, keine `Math.random()`/`Date.now()`.
- Linien mit **DrawSVGPlugin** zeichnen (nicht `pathLength` + Dash – das springt).
- 4K60-Render: Umgebungsvariable `FFMPEG_PROCESS_TIMEOUT_MS=3600000` setzen, sonst bricht das
  Auslesen der Videos nach 300 s mit `VIDEO_EXTRACTION_FAILED` ab. Quelle in voller Auflösung und
  60 fps schneiden, nicht aus dem 1080p-Rohschnitt hochskalieren. Dauer: ~80 min pro Minute Video.
- Große Dateien (> 30 MB) über die Claude-App (`SendUserFile`) oder Slack-DM ausliefern.
