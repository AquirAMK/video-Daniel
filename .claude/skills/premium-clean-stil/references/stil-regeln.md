# Stil-Regeln (verbindlich für jedes Video der Serie)

Maße für **1920 × 1080 (16:9)**. Für 9:16 (1080 × 1920) alle px-Werte × 0,75 und Captions ins
obere Drittel über den Kopf setzen.

## 1. Farbe

Tokens (in `:root` der Vorlage):

| Token | Wert | Einsatz |
|---|---|---|
| `--espresso` | `#17110d` | Grundfläche Vollbild-Szenen |
| `--espresso-2` | `#241a13` | Verlaufs-Mitte |
| `--ink` | `#1e1611` | dunkle Caption-Schrift auf heller A-Roll |
| `--bronze` | `#6b4c17` | Akzentwort in Captions auf heller A-Roll |
| `--cream` | `#f4ecdd` | Text auf dunklem Grund |
| `--gold` | `#d4af6a` | **die eine Akzentfarbe**: Linien, Schlüsselwörter, Flash, Rahmen |
| `--gold-deep` | `#a8813f` | Icon-Striche |
| `--gold-light` | `#f0d49a` | Leuchtpunkt, Ping-Ringe, Glow |

- Verteilung 60-30-10: 60 % dunkler Grund/A-Roll, 30 % Creme/Neutral, **10 % Gold**.
- Gold nur auf Linien, Glows und **einem** Schlüsselwort – nie flächig auf Fließtext.
- Vollbild-Hintergründe: radialer Verlauf, Mitte leicht golden aufgehellt
  (`radial-gradient(60% 55% at 50% 42%, rgba(201,163,91,.2), transparent 70%)` über
  `radial-gradient(#221810 → #120d0a)`), darüber Korn (`grain.png`, overlay, 16 %).
- Goldlinien auf dunklem Grund bekommen einen weichen Glow:
  `filter: drop-shadow(0 0 6px rgba(240,212,154,.45))`.
- Andere Marke? Nur die Tokens tauschen – Struktur (dunkel + eine Akzentfarbe) bleibt.

## 2. Typografie

**Eine Familie: Archivo (variabel, 100–900, normal + kursiv)**, liegt als woff2 in `vorlage/assets/fonts/`.
Kontrast entsteht über Gewicht, Größe und Kursiv – nicht über eine zweite Schrift.

| Rolle | Stil | Größe (16:9) | Laufweite |
|---|---|---|---|
| Einleitung / Kleintext | 600, Versalien | 28–36 px | +0,06–0,08 em |
| Schlüsselwort | 900, Versalien | 68–100 px | −0,01 em |
| Akzentwort | 900 **kursiv**, Gold/Bronze | 72–140 px | −0,01 em |
| Überschrift klein (Szenen-Label) | 700, Versalien, Gold | 28 px | +0,3 em |
| Hook-Wort / Endkarte | 900 kursiv | 137–170 px | −0,01 em |
| UI-Text (Kontaktzeile, Icon-Labels) | 600–700, **normale Schreibung** | 34–36 px | 0 |

- Haupttexte in **Versalien** (`#root { text-transform: uppercase }`). Kleine UI-Texte
  (Kontaktdaten, Labels) mit Klasse `.normal` ausnehmen.
- Zeilenabstand großer Wörter 0,98–1,0.
- Echte Umlaute und ß, deutsche Anführungszeichen „…“. Rechtschreibung vor jedem Render prüfen.

## 3. Rhythmus

| Kennzahl | Wert |
|---|---|
| Neues Element (Caption, Punch-in, Szene) | alle **2–3,5 s** |
| Ununterbrochene A-Roll ohne Ereignis | **≤ 4 s** |
| Vollbild-Szenen | 2,5–8 s, auf Takt-Grenzen |
| Pausen zwischen Sätzen | weggeschnitten, ≤ 0,2 s Luft |
| Hook | erstes Text-Element in den ersten **0,5 s** |

Jedes Element startet **0–3 Frames vor** dem Wort (`LEAD = 0.05 s`), nie danach.

## 4. Captions auf der A-Roll

- Nur **1–4 Wörter** gleichzeitig, zweistufig: kleine Einleitung (600, 28 px) über/unter einem
  großen Schlüsselwort (900, 68 px). Optional eine dritte kleine Zeile.
- Wörter erscheinen **einzeln** per Blur-in, bleiben bis zum Ende der Phrase, dann Blur-out 0,16 s.
- **Position:** oberes Drittel, **neben dem Kopf**, abwechselnd links (`L`) und rechts (`R`).
  Nie übers Gesicht, nie unten.
- Pro Block höchstens **ein** Wort als Akzent (kursiv, Bronze auf heller / Gold auf dunkler A-Roll).
- Zwei Farbvarianten:
  - `.cap.hell` – helle Wand hinter dem Sprecher: dunkle Schrift (`--ink`) mit cremefarbenem
    Glow (`text-shadow: 0 0 22px rgba(255,244,224,.85)`).
  - `.cap.dunkel` – dunkler Hintergrund: Creme-Schrift mit dunklem weichem Schatten.
- Zu lange Wörter werden automatisch auf die Zonenbreite verkleinert (in der Vorlage eingebaut).

## 5. Bewegung

| Bewegung | Werte |
|---|---|
| **Blur-in** (Standard) | opacity 0→1, y +16→0, blur 10→0 px, **0,34 s, expo.out** |
| Blur-in groß | y +22–40, blur 14–18 px, 0,38–0,6 s |
| Buchstaben-Staffel | 30–35 ms Versatz pro Zeichen |
| **Blur-out** | opacity 1→0, blur 0→10 px, **0,16–0,2 s, power2.in** (schneller als rein) |
| **Linie zeichnen** | DrawSVG 0→100 %, 0,45–1,1 s, power2.inOut; Leuchtpunkt läuft an der Spitze, Ping-Ring beim Ankommen |
| Kachel-Pop | scale 0,6→1, y +26, blur 12, 0,46 s, expo.out |
| **Punch-in** | Kamera 1.00 → 1.15–1.20 um den Kopf in 0,2 s, power2.out |
| **Drift** | zwischen Punch-ins linear +0,02 Skalierung – das Bild steht nie still |
| Vollbild-Push | Szenen-Kamera 1.00 → 1.04–1.05 über die ganze Szene, linear |
| Endkarten-Linie | scaleX 0→1, 0,6 s, power3.out, genau auf dem Schlussschlag |

Easing immer **schnell rein, langsam aus**. Kein Bounce, kein Overshoot, kein Wackeln.

## 6. Übergänge

1. **Gold-Flash** (Standard): radialer Gold-Glow wächst in 0,14 s von einer Bildkante, darunter eine
   creme Fläche (88 %) für 0,07 s – **Peak exakt auf dem Schnitt**, danach 0,22–0,3 s Abklingen.
   Richtung von Flash zu Flash wechseln (links, rechts, unten).
2. **Weich + dunkel**: A-Roll in 0,3 s auf blur 16 px / brightness 0,55, Vignette 62 % – Bühne
   für Statement-Szenen und die Endkarte (dort 0,7 s).
3. **Invert-Flash**: 2 Frames Negativ, höchstens einmal pro Video.
4. **Blur-Rückkehr**: Rückweg in die A-Roll mit blur 22 → 0 px in 0,36 s.

Pro Video maximal **2–3 Arten**. Szenenwechsel liegen auf Downbeats der Musik.

## 7. Konstanten

- Abgerundete Ecken (Kacheln 40 px Radius), feine Goldkanten 1,5 px mit 60 % Deckkraft,
  weicher Gold-Glow statt harter Schatten.
- Viel Luft, **eine Aussage pro Szene**.
- Feines Korn auf allen Vollbild-Szenen.
- Icons: Linien-Icons, 3 px Strich, runde Enden, Farbe `--gold-deep`.

## 8. A-Roll

- Jump-Cuts ohne Pausen, Punch-ins im Wechsel (1.00 / 1.15 / 1.20) auf betonten Wörtern.
- Kopfposition (`PLAN.head`) einmal pro Einstellung messen (Snapshot), Punch-ins skalieren um den Kopf.
- Bei zwei Einstellungen/Sprechern je eine Kopfposition.

## 9. Do / Don't

| ✅ Do | ❌ Don't |
|---|---|
| eine Akzentfarbe (Gold) | bunte Captions, Emojis |
| ein kursives Wort pro Block | jedes Wort hervorheben |
| Blur-in, expo.out | Bounce, Shake, Glitch |
| Linien, die Dinge verbinden | dekorative Linien ohne Bezug |
| wortgenaues Timing | Grafik kommt nach dem Wort |
| Wiederholung derselben Bausteine | jede Folge neue Effekte |
| Kamera immer leicht in Bewegung | eingefrorene Vollbilder |
