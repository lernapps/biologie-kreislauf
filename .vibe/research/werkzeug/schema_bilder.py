#!/usr/bin/env python3
"""Erzeugt drei Schema-Bilder nach src/images/: rauchen-atemweg.svg, papier-flaeche.svg, darmzotte-schema.svg.
Aufruf: python3 .vibe/research/werkzeug/schema_bilder.py   (fester Zufalls-Startwert, Ergebnis ist wiederholbar)
Eigene Zeichnungen, CC BY-SA 4.0, Oliver Jägle. Kein Text im SVG, unten rechts bleibt Platz für das Lizenzzeichen."""
import math, random
from pathlib import Path

ZIEL = Path(__file__).resolve().parents[3] / "src/images"
KOPF = "<!-- Eigene Zeichnung, CC BY-SA 4.0, Oliver Jägle. Unten rechts ist Platz für das Lizenzzeichen frei. -->\n"
f = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")


def klecks(r, cx, cy, rad, n=7, streu=0.35):
    """unregelmäßiger, weich gerundeter Fleck"""
    p = []
    for i in range(n):
        a = 2 * math.pi * i / n + r.uniform(-0.2, 0.2)
        d = rad * r.uniform(1 - streu, 1 + streu)
        p.append((cx + d * math.cos(a) * 1.25, cy + d * math.sin(a) * 0.8))
    m = [((p[i][0] + p[(i + 1) % n][0]) / 2, (p[i][1] + p[(i + 1) % n][1]) / 2) for i in range(n)]
    s = f"M{f(m[-1][0])} {f(m[-1][1])}"
    for i in range(n):
        s += f"Q{f(p[i][0])} {f(p[i][1])} {f(m[i][0])} {f(m[i][1])}"
    return s + "Z"


def rauchen():
    r = random.Random(7)
    o = [KOPF, '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400" role="img">\n',
         "  <title>Die Wand eines Atemwegs im Schnitt: links ohne Rauch, rechts mit Rauch</title>\n",
         "  <desc>Vereinfachtes Schema in zwei Hälften, getrennt durch eine senkrechte Linie. Links, ohne Rauch: Auf den Wandzellen stehen viele feine Flimmerhärchen, alle gleich nach rechts geneigt. Darauf liegt eine dünne, hellgelbe Schleimschicht mit einigen runden grauen Staubkörnchen. Ein Pfeil zeigt, dass die Härchen den Schleim samt Staub weiterschieben, in Richtung Mund. Darüber ist hellblau die Luft im Rohr. Rechts, mit Rauch: Die Härchen sind kurz, geknickt und liegen kreuz und quer. Der Schleim ist dick und staut sich, es gibt keinen Pfeil. Dunkelbraune, unregelmäßige Teerflecken sitzen auf der Wand und im Schleim. In der Luft schweben graue Rauchwölkchen.</desc>\n",
         '  <rect width="640" height="400" fill="#f7f4ec"/>\n',
         '  <rect width="640" height="354" fill="#dceefa"/>\n']
    def wand(x0, x1):
        s = f'    <rect x="{x0}" y="352" width="{x1 - x0}" height="48" fill="#dfa48c"/>\n    <g fill="#f4cbb8" stroke="#7a3b2e" stroke-width="2.5" stroke-linejoin="round">'
        n = 7
        b = (x1 - x0) / n
        for i in range(n):
            s += f'<rect x="{f(x0 + i * b)}" y="282" width="{f(b)}" height="70"/>'
        s += '</g>\n    <g fill="#b5654f" stroke="#7a3b2e" stroke-width="1.5">'
        for i in range(n):
            s += f'<ellipse cx="{f(x0 + (i + .5) * b)}" cy="326" rx="10" ry="12"/>'
        return s + "</g>\n"
    # ---------- links: ohne Rauch
    o.append('  <g id="g-gesund">\n' + wand(0, 318))
    d = "".join(f"M{f(x)} 282q2 -22 13 -38" for x in [4 + i * 6.6 for i in range(45)])
    o.append(f'    <g id="flimmerhaerchen-gesund"><path d="{d}" fill="none" stroke="#5a2a20" stroke-width="2" stroke-linecap="round"/></g>\n')
    o.append('    <g id="schleim-gesund"><path d="M-4 222 Q36 214 80 221 T160 220 T240 221 T318 219 L318 249 Q280 255 240 249 T160 250 T80 249 T-4 250 Z" fill="#f5e27a" fill-opacity=".8" stroke="#7a6200" stroke-width="2.5" stroke-linejoin="round"/></g>\n')
    st = [(34, 236, 4.5), (92, 233, 3.6), (131, 239, 4.6), (188, 234, 4), (236, 237, 4.8), (287, 235, 3.8), (60, 150, 3.6), (150, 185, 3.4), (228, 120, 3.6)]
    o.append('    <g id="staub" fill="#8a8a8a" stroke="#1c1c1c" stroke-width="1.8">' + "".join(f'<circle cx="{x}" cy="{y}" r="{q}"/>' for x, y, q in st) + "</g>\n")
    o.append('    <g id="pfeil-schleim"><path d="M70 196 L236 196" fill="none" stroke="#333" stroke-width="7" stroke-linecap="round"/><path d="M262 196 L232 180 L232 212 Z" fill="#333" stroke="#333" stroke-width="3" stroke-linejoin="round"/></g>\n  </g>\n')
    # ---------- rechts: mit Rauch
    o.append('  <g id="g-rauch">\n' + wand(322, 640))
    d = ""
    for i in range(34):
        x = 334 + i * 9 + r.uniform(-2, 2)
        a = r.uniform(-1.1, 1.1)
        b = a + r.choice([-1, 1]) * r.uniform(1.0, 2.0)
        l1, l2 = r.uniform(10, 15), r.uniform(8, 12)
        d += f"M{f(x)} 282l{f(l1 * math.sin(a))} {f(-l1 * math.cos(a))}l{f(l2 * math.sin(b))} {f(-l2 * math.cos(b) * .6)}"
    o.append(f'    <g id="flimmerhaerchen-rauch"><path d="{d}" fill="none" stroke="#5a2a20" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>\n')
    o.append('    <g id="schleim-rauch"><path d="M322 190 Q340 150 378 168 Q402 136 440 160 Q470 182 498 158 Q530 132 556 164 Q590 146 612 172 Q632 176 644 168 L644 262 Q600 268 560 261 T480 263 T400 261 T322 263 Z" fill="#f5e27a" fill-opacity=".82" stroke="#7a6200" stroke-width="2.5" stroke-linejoin="round"/></g>\n')
    o.append('    <g id="staub-rauch" fill="#8a8a8a" stroke="#1c1c1c" stroke-width="1.8"><circle cx="352" cy="228" r="4.2"/><circle cx="436" cy="240" r="3.8"/><circle cx="527" cy="236" r="4.4"/><circle cx="604" cy="240" r="3.8"/></g>\n')
    tp = [(352, 277, 9), (421, 276, 10), (486, 278, 8), (548, 276, 10), (612, 277, 9),
          (366, 198, 9), (410, 220, 11), (455, 196, 8), (492, 224, 10), (540, 198, 11), (580, 222, 9), (616, 200, 7), (398, 176, 6)]
    o.append('    <g id="teer" fill="#4a2c1a" stroke="#1f0f06" stroke-width="1.5" stroke-linejoin="round">' + "".join(f'<path d="{klecks(r, x, y, q)}"/>' for x, y, q in tp) + "</g>\n")
    wolken = [[(372, 70, 17), (394, 60, 21), (418, 72, 16), (396, 80, 15)], [(500, 104, 15), (520, 94, 19), (543, 103, 16), (522, 112, 14)], [(580, 50, 13), (598, 43, 16), (616, 52, 12)], [(446, 124, 10), (460, 118, 12), (473, 126, 9)]]
    s = '    <g id="rauch">'
    for w in wolken:
        s += '<g fill="#c4c4c4" stroke="#555" stroke-width="4">' + "".join(f'<circle cx="{x}" cy="{y}" r="{q}"/>' for x, y, q in w) + '</g><g fill="#c4c4c4">' + "".join(f'<circle cx="{x}" cy="{y}" r="{q}"/>' for x, y, q in w) + "</g>"
    o.append(s + "</g>\n  </g>\n")
    o.append('  <rect x="316" y="0" width="8" height="400" fill="#f7f4ec"/><path d="M320 6 L320 394" stroke="#333" stroke-width="3" stroke-linecap="round"/>\n</svg>\n')
    return "".join(o)


def papier():
    r = random.Random(11)
    o = [KOPF, '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 340" role="img">\n',
         "  <title>Dasselbe Blatt Papier in zwei gleich großen Kästen: links flach, rechts zerknüllt</title>\n",
         "  <desc>Zwei gleich große, oben offene Kästen von der Seite. Im linken Kasten liegt ein Blatt Papier flach auf dem Boden und bedeckt ihn ganz. Im rechten Kasten liegt ein zerknülltes Blatt mit vielen Falten, es füllt viel Raum. Unter jedem Kasten steht ein Rechteck als Zeichen für die Fläche des Blattes. Beide Rechtecke sind gleich groß und durch einen Doppelpfeil mit Gleichheitszeichen verbunden; das rechte Rechteck hat gestrichelte Knickspuren. Das heißt: Es ist dasselbe Blatt, dieselbe Fläche steckt rechts in kleinem Raum.</desc>\n",
         '  <rect width="640" height="340" fill="#f7f4ec"/>\n']
    def kasten(x):
        return (f'<path d="M{x} 26 L{x} 200 L{x + 250} 200 L{x + 250} 26" fill="#e6d3ad" stroke="#5c3d14" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>')
    o.append(f'  <g id="kasten-flach">{kasten(40)}</g>\n')
    o.append('  <g id="blatt-flach"><rect x="48" y="184" width="234" height="10" rx="2" fill="#fff" stroke="#222" stroke-width="2.5"/></g>\n')
    o.append(f'  <g id="kasten-knuell">{kasten(350)}</g>\n')
    cx, cy, n = 475, 114, 16
    aus = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = r.uniform(.84, 1.06)
        aus.append((cx + 110 * k * math.cos(a), min(cy + 82 * k * math.sin(a), 195)))
    inn = []
    for i in range(n // 2):
        a = 2 * math.pi * (2 * i + 1) / n + r.uniform(-.15, .15)
        k = r.uniform(.4, .62)
        inn.append((cx + 104 * k * math.cos(a), cy + 76 * k * math.sin(a)))
    c = (cx + 6, cy - 5)
    farben = ["#ffffff", "#ffffff", "#ececec", "#d9d9d9", "#c9c9c9"]
    P = lambda *pts: "M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts) + "Z"
    s = '  <g id="blatt-knuell" stroke="#444" stroke-width="1.5" stroke-linejoin="round">'
    m = n // 2
    for i in range(m):
        a, b, d2 = aus[2 * i], aus[2 * i + 1], aus[(2 * i + 2) % n]
        for pts in [(a, b, inn[i]), (b, d2, inn[i]), (d2, inn[i], inn[(i + 1) % m]), (inn[i], inn[(i + 1) % m], c)]:
            s += f'<path d="{P(*pts)}" fill="{r.choice(farben)}"/>'
    s += f'<path d="{P(*aus)}" fill="none" stroke="#222" stroke-width="2.8"/></g>\n'
    o.append(s)
    o.append('  <g id="flaeche-flach"><rect x="100" y="236" width="130" height="84" fill="#fff" stroke="#222" stroke-width="2.5"/></g>\n')
    o.append('  <g id="flaeche-knuell"><rect x="410" y="236" width="130" height="84" fill="#fff" stroke="#222" stroke-width="2.5"/>'
             '<path d="M410 262 L452 236 M410 300 L470 278 L540 296 M470 278 L452 236 M470 278 L500 320 M470 278 L540 252 M436 320 L470 278" fill="none" stroke="#555" stroke-width="1.6" stroke-dasharray="5 4"/></g>\n')
    o.append('  <g id="pfeil-gleich" stroke="#333" stroke-linecap="round" stroke-linejoin="round"><path d="M262 290 L378 290" fill="none" stroke-width="5"/><path d="M244 290 L264 279 L264 301 Z M396 290 L376 279 L376 301 Z" fill="#333" stroke-width="2"/><path d="M304 256 L336 256 M304 268 L336 268" fill="none" stroke-width="5"/></g>\n</svg>\n')
    return "".join(o)


KRUME = "M3 16C1 6 11 0 20 3C30 0 37 9 33 19C35 28 25 32 17 29C8 32 2 25 3 16Z"


def darm():
    o = [KOPF, '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400" role="img">\n',
         "  <title>Darmzotten im Schnitt: Nährstoff-Teilchen wandern aus dem Darm ins Blut</title>\n",
         "  <desc>Vereinfachtes Schema der Innenwand des Dünndarms. Drei Darmzotten ragen wie Finger nach oben in die hellbraune Darmhöhle. In jeder Zotte steigt links ein hellrotes Blutgefäß auf, rechts führt ein violettes Blutgefäß mit gestrichelter Mittellinie wieder hinab; feine Quergefäße verbinden beide wie die Sprossen einer Leiter. In der Darmhöhle schweben kleine goldbraune Nährstoff-Teilchen, die wie Brotkrumen aussehen. Pfeile zeigen, wie sie durch die Wand der Zotten zu den Blutgefäßen wandern; einige Teilchen sind schon im Blut. Unter den Zotten liegt die Darmwand mit einer gestreiften Muskelschicht.</desc>\n",
         '  <defs><path id="krume" d="' + KRUME + '"/></defs>\n',
         '  <g id="darmhoehle"><rect width="640" height="400" fill="#ead9b8"/></g>\n']
    C = [130, 320, 510]
    def umriss(h, y0, top, yb):
        s = f"M-6 {yb} L-6 {y0}"
        for cx in C:
            s += f" L{cx - h - 16} {y0} Q{cx - h} {y0} {cx - h} {y0 - 16} L{cx - h} {top} A{h} {h} 0 0 1 {cx + h} {top} L{cx + h} {y0 - 16} Q{cx + h} {y0} {cx + h + 16} {y0}"
        return s + f" L646 {y0} L646 {yb} Z"
    o.append('  <g id="darmwand">\n    <rect y="346" width="640" height="54" fill="#d98880"/>\n'
             '    <path d="M0 346 L640 346" stroke="#6e130c" stroke-width="2.5"/>\n'
             '    <path d="M8 360 Q30 354 52 360 M70 360 Q92 354 114 360 M132 360 Q154 354 176 360 M194 360 Q216 354 238 360 M256 360 Q278 354 300 360 M318 360 Q340 354 362 360 M380 360 Q402 354 424 360 M442 360 Q464 354 486 360 M504 360 Q526 354 548 360 M566 360 Q588 354 610 360 '
             'M36 374 Q58 368 80 374 M98 374 Q120 368 142 374 M160 374 Q182 368 204 374 M222 374 Q244 368 266 374 M284 374 Q306 368 328 374 M346 374 Q368 368 390 374 M408 374 Q430 368 452 374 M470 374 Q492 368 514 374 M532 374 Q554 368 576 374 '
             'M8 388 Q30 382 52 388 M70 388 Q92 382 114 388 M132 388 Q154 382 176 388 M194 388 Q216 382 238 388 M256 388 Q278 382 300 388 M318 388 Q340 382 362 388 M380 388 Q402 382 424 388 M442 388 Q464 382 486 388 M504 388 Q526 382 548 388" fill="none" stroke="#6e130c" stroke-width="2.5" stroke-linecap="round"/>\n  </g>\n')
    o.append(f'  <g id="zotte"><path d="{umriss(54, 296, 124, 346)}" fill="#f2b7a2" stroke="#7a2f22" stroke-width="3" stroke-linejoin="round"/>'
             f'<path d="{umriss(41, 309, 124, 346)}" fill="#fbe6dc" stroke="#b9705c" stroke-width="1.5" stroke-linejoin="round"/></g>\n')
    # Blutgefäße
    rot, vio, sprossen, mitte = "M-6 322 L646 322", "M-6 336 L646 336", "", "M-6 336 L646 336"
    for cx in C:
        rot += f" M{cx - 22} 322 L{cx - 22} 128 Q{cx - 22} 100 {cx} 100"
        v = f" M{cx + 22} 336 L{cx + 22} 128 Q{cx + 22} 100 {cx} 100"
        vio += v
        mitte += f" M{cx + 22} 330 L{cx + 22} 132"
        for y in (148, 190, 232, 274):
            sprossen += f"M{cx - 22} {y} Q{cx} {y - 12} {cx + 22} {y}"
    o.append('  <g id="blutgefaess" fill="none" stroke-linecap="round" stroke-linejoin="round">\n'
             f'    <path d="{sprossen}" stroke="#7a1f3a" stroke-width="3"/>\n'
             f'    <path d="{rot}" stroke="#6e130c" stroke-width="10"/><path d="{rot}" stroke="#e0392b" stroke-width="6"/>\n'
             f'    <path d="{vio}" stroke="#3d1027" stroke-width="10"/><path d="{vio}" stroke="#8c2f5a" stroke-width="6"/>\n'
             f'    <path d="{mitte}" stroke="#f6dbe6" stroke-width="1.6" stroke-dasharray="5 6" stroke-linecap="butt"/>\n  </g>\n')
    # Nährstoff-Teilchen (Mittelpunkte) und Pfeile
    aussen = [(30, 150), (42, 252), (224, 120), (226, 214), (414, 150), (416, 250), (606, 130), (600, 232), (130, 34), (320, 30), (510, 36), (230, 46), (420, 60), (60, 60)]
    innen = [(152, 211), (342, 169), (532, 253), (152, 295), (430, 336), (250, 336)]
    k = lambda x, y, s=.5: f'<use href="#krume" transform="translate({f(x - 18 * s)} {f(y - 16 * s)}) scale({s})"/>'
    o.append('  <g id="naehrstoff-teilchen" fill="#d9a441" stroke="#333" stroke-width="3.4" stroke-linejoin="round">' + "".join(k(x, y) for x, y in aussen) + "".join(k(x, y, .44) for x, y in innen) + "</g>\n")
    pf = [(44, 150, 1), (56, 252, 1), (210, 120, -1), (240, 214, 1), (400, 150, -1), (430, 250, 1), (592, 130, -1), (586, 232, -1)]
    s = '  <g id="pfeil-naehrstoff" stroke="#222" stroke-linecap="round" stroke-linejoin="round">'
    for x, y, r_ in pf:
        e = x + 42 * r_
        s += f'<path d="M{x} {y} L{e - 8 * r_} {y}" fill="none" stroke-width="3.2"/><path d="M{e} {y} L{e - 10 * r_} {y - 6.5} L{e - 10 * r_} {y + 6.5} Z" fill="#222" stroke-width="1.5"/>'
    o.append(s + "</g>\n</svg>\n")
    return "".join(o)


for name, fn in [("rauchen-atemweg", rauchen), ("papier-flaeche", papier), ("darmzotte-schema", darm)]:
    p = ZIEL / f"{name}.svg"
    p.write_text(fn(), encoding="utf8")
    print(p.name, p.stat().st_size, "Bytes")
