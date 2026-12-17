# Animations-Rezepte

Alle Helfer stecken fertig im Script von `vorlage/index.html`. Pro Video wird **nur** der Block
`PLAN`, die `data-start`/`data-duration` der Szenen und der Text im DOM geändert.

Grundregeln für HyperFrames (siehe `/hyperframes-core`):
- eine pausierte Root-Timeline, registriert als `window.__timelines["main"]`
- jede Animation als `tl.fromTo(..., { immediateRender: false }, Zeit)` → seek-sicher
- keine Zufallswerte, keine Uhrzeit, keine Netzwerkzugriffe
- Szenen sind `<div class="clip scene" data-start=… data-duration=…>`; im Script liest
  `start("#id")` / `end("#id")` diese Werte, alle Szenen-Tweens sind relativ dazu

## Helfer (Signaturen)

| Helfer | Wirkung |
|---|---|
| `wIn(el, t, {y, blur, d})` | Blur-in ab `t − 0,05 s` (Standard: y 16, blur 10, 0,34 s, expo.out) |
| `gOut(el, t, d=0.18)` | Blur-out, power2.in |
| `letters(el, t, {y, blur, step})` | zerlegt den Text in Buchstaben, Staffel 0,03 s |
| `words(sel, [t1, t2, …], o)` | `<span>`-Wörter einer `.words`-Zeile nacheinander |
| `draw(path, t, d, ease, from)` | Linie zeichnet sich (DrawSVG); `from "50% 50%"` = wächst aus der Mitte |
| `tip(dot, path, ping, t, d)` | Leuchtpunkt fährt mit der Linienspitze, Ping-Ring am Ende |
| `pop(el, t)` | Kachel-Pop (scale 0,6 → 1, Blur) |

## PLAN-Felder

```js
heads:   { A: [x, y] }            // Kopfmitte je Einstellung, per Snapshot messen
cam:     [{ t, s, head, set }]    // Punch-in auf s (0,2 s) bzw. harter Sprung (set:true), dazwischen Drift +0,02
camEnd:  Videolänge
flashes: [[t, ox, oy]]            // Gold-Flash, Peak auf t; Versatz bestimmt die Kante (−1300 = links)
invert:  [t]                      // 2-Frame-Negativ, max. 1×
caps:    [{ zone: "R"|"L", look: "hell"|"dunkel", out, lines: [{ cls, w: [[Wort, t], …] }] }]
```

Caption-Zeilen: `cls: "s"` klein, `"b"` groß, `"b akzent"` groß kursiv (Bronze/Gold).
Typisch: `s` + `b`, oder `s` + `b akzent` + `s`. Ein Block steht 1,5–3 s.

## Szenen anlegen

Neue Szene = DOM-Block kopieren, IDs umbenennen, Script-Block `{ const S = start("#…") … }`
kopieren und Offsets an die Wörter anpassen. Typische Offsets:

**Vollbild-Wort** (2,5–3 s, meist ein Takt)
- `S` Kamera-Push 1,00 → 1,05 über die ganze Szene
- `S+0,05` Rahmen zeichnet sich aus der Mitte (1,1 s)
- `S+0,3…` kleine Einleitung Wort für Wort
- `S+0,5` großes Wort Buchstabe für Buchstabe

**Statement „von A bis B“** (3–3,5 s, über weicher A-Roll)
- `S−0,08` A-Roll blur 16 px / brightness 0,55 + Vignette
- `S+0,3` „vom“ · `S+0,45` Wort A · `S+0,95` Linie + Leuchtpunkt (0,8 s) · `S+1,75` Wort B (gold kursiv)
- `S+2,4…` Unterzeile · `E−0,1` alles Blur-out, A-Roll hart zurück (danach Flash oder Invert)

**Icon-Flow** (4–8 s)
- Kacheln poppen **exakt auf dem Wort** des Aufzählungspunkts, Label 0,04 s danach
- Verbindungsbögen zeichnen sich 0,45 s **vor** der nächsten Kachel und kommen an, wenn sie erscheint
- Ringe im Hintergrund zeichnen sich langsam (1,5–1,7 s), gegenläufig
- Optional Phase 2: Gruppe nach oben schieben (y −250, scale 0,8, opacity 0,38) und eine
  Wachstumskurve mit `draw` + `tip` zeichnen, darauf ein großes Gold-Wort

**Endkarte** (3,5–4 s)
- `S` A-Roll blur 18 / brightness 0,5 (0,7 s)
- `S+0,5…` kleine Zeile · `S+1,2` großes Gold-Wort (0,6 s) + langsamer Scale 1,03
- `S+1,75` Schlusszeile · `S+1,8` dunkler Hintergrund blendet über
- **Goldlinie auf den Schlussschlag der Musik**, Kontaktzeile 0,15 s danach

## Gezogene Linien bauen

- Pfade als SVG im 1920×1080-viewBox, `fill:none`, `stroke: var(--gold)`, runde Enden.
- Glow über die Klasse `.gold-line` (drop-shadow).
- Geschwungene Verbindungen: kubische Bézier `M x0 y0 C …` – Bögen abwechselnd nach oben/unten.
- Länge der Animation ≈ 0,45 s für kurze Verbinder, 0,8–1,1 s für lange Linien.

## Typische Fehler

- Linie „poppt“ statt zu zeichnen → DrawSVGPlugin benutzen, nicht `pathLength` + Dasharray.
- Element erscheint nach dem Wort → Zeiten aus dem Wort-Transkript nehmen, `LEAD` nicht entfernen.
- Kamera steht still → nach jedem `cam`-Eintrag läuft automatisch ein Drift; zwischen zwei Einträgen
  mindestens 0,3 s Abstand lassen.
- Caption über dem Gesicht → Zonen `.cap.R` / `.cap.L` in der CSS an die Kopfposition anpassen.
