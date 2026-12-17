#!/bin/bash
# Finales Master in 4K60 (3840 × 2160, 60 fps) rendern und mastern.
# Aufruf: render_4k60.sh <projektordner> <ausgabe.mp4>
# Voraussetzung: Die A-Roll im Projekt ist bereits in 4K60 geschnitten (aus der Originaldatei,
# nicht aus einem 1080p-Rohschnitt hochskaliert). Dauer: ca. 80 min pro Minute Video.
# FFMPEG_PROCESS_TIMEOUT_MS: Der Standard (300 s) reicht nicht, um 4K60-Videos zu extrahieren
# (Fehler VIDEO_EXTRACTION_FAILED; ffmpeg_timeout).
# Optional: HF_VERSION (Standard 0.8.138), FG=freisteller_4k.mov für Text hinter dem Sprecher.
set -euo pipefail
PROJ="$(cd "${1:?projektordner}" && pwd)"
OUT="$(realpath -m "${2:?ausgabe.mp4}")"
HERE="$(cd "$(dirname "$0")" && pwd)"
HF="${HF_VERSION:-0.8.138}"
RAW="$PROJ/renders/master_4k60_raw.mp4"
mkdir -p "$PROJ/renders"
cd "$PROJ"
FFMPEG_PROCESS_TIMEOUT_MS=3600000 npx --yes "hyperframes@$HF" render \
  -o "$RAW" --fps 60 --resolution landscape-4k --quality delivery
VENC="-c:v libx264 -preset medium -crf 15 -profile:v high -level 5.2" \
  "$HERE/finish.sh" "$RAW" "$OUT"
