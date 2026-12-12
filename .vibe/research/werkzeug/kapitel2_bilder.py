#!/usr/bin/env python3
"""Erzeugt die Schema-Bilder und Szenen für Kapitel 2 (Blut und Kreislauf).

Aufruf: python3 .vibe/research/werkzeug/kapitel2_bilder.py
Schreibt nach src/images/: blut-bestandteile.svg, blutgefaesse.svg, doppelkreislauf.svg,
klasse-6b-blut.svg, pulstasten.svg, klasse-6b-puls.svg
Eigene Zeichnungen, CC BY-SA 4.0, Oliver Jägle. Kein Text im Bild, kein Skript, keine externen Verweise.
Die Figuren-<defs> werden unverändert aus klasse-6b-atmen.svg übernommen.
Danach: node .vibe/research/werkzeug/kapitel2_vorschau.cjs (Prüfung + PNG-Vorschau).
"""
import math
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BILDER = ROOT / "src" / "images"
KOPF = "<!-- Eigene Zeichnung, CC BY-SA 4.0, Oliver Jägle. Unten rechts ist Platz für das Lizenzzeichen frei. -->\n"
BG = "#f7f4ec"

# Farben
PLASMA = "#fbf0c0"
WAND = "#f1c3b6"
WAND_L = "#6e1f2c"
KERN_W = "#b5646a"
ROT = "#e2503f"
ROT_L = "#5a0c08"
DELLE = "#f6a597"
WEISS = "#e6def0"
WEISS_L = "#4f3f73"
WEISS_K = "#8f7bb8"
PLATT = "#f39a2e"
PLATT_L = "#7a3d00"
O2REICH = "#e0392b"
O2REICH_L = "#6e130c"
O2ARM = "#8c2f5a"
O2ARM_L = "#3d1027"
HAUT = "#d9a67a"
HAUT_L = "#5e3a1c"


def f(x):
    s = f"{x:.1f}"
    return s[:-2] if s.endswith(".0") else s


def svg(name, w, h, title, desc, body, defs=""):
    out = (
        KOPF
        + f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img">\n'
        + f"  <title>{title}</title>\n  <desc>{desc}</desc>\n"
        + (f"  <defs>\n{defs}\n  </defs>\n" if defs else "")
        + body
        + "\n</svg>\n"
    )
    (BILDER / name).write_text(out, encoding="utf8")
    print(f"{name}: {len(out.encode('utf8'))} Bytes")


def figuren_defs(*ids):
    """Kopiert die genannten <g id=…> unverändert aus den defs von klasse-6b-atmen.svg."""
    quelle = (BILDER / "klasse-6b-atmen.svg").read_text(encoding="utf8")
    defs = quelle.split("<defs>")[1].split("</defs>")[0]
    teile = []
    for i in ids:
        m = re.search(r'    <g id="' + i + r'".*?\n    </g>', defs, re.S)
        teile.append(m.group(0))
    return "\n".join(teile)


def pfeil(x1, y1, x2, y2, farbe, breite=3, kopf=9):
    """Gerader Pfeil mit Dreieckspitze bei (x2,y2)."""
    a = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - kopf * 1.5 * math.cos(a), y2 - kopf * 1.5 * math.sin(a)
    return (
        f'<path d="M{f(x1)} {f(y1)} L{f(bx)} {f(by)}" stroke="{farbe}" stroke-width="{breite}" stroke-linecap="round" fill="none"/>'
        + spitze(x2, y2, a, kopf, farbe, farbe, 1)
    )


def spitze(x, y, a, g, fill, stroke, sw=1.5):
    """Dreieck mit Spitze bei (x,y), Richtung a (Bogenmaß), Größe g."""
    bx, by = x - g * 1.6 * math.cos(a), y - g * 1.6 * math.sin(a)
    px, py = -math.sin(a) * g, math.cos(a) * g
    return f'<path d="M{f(x)} {f(y)} L{f(bx + px)} {f(by + py)} L{f(bx - px)} {f(by - py)} Z" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'


# ---------- Blutzellen ----------
SEITE = "M-17 0 C-17 -7.5 -10 -7.5 -6 -4.5 C-2 -2.5 2 -2.5 6 -4.5 C10 -7.5 17 -7.5 17 0 C17 7.5 10 7.5 6 4.5 C2 2.5 -2 2.5 -6 4.5 C-10 7.5 -17 7.5 -17 0 Z"


def rotes(x, y, art, w=0, s=1):
    """Rotes Blutkörperchen: 'oben' Draufsicht, 'schraeg' gekippt, 'seite' Seitenansicht. Radius 17."""
    t = f'transform="translate({f(x)} {f(y)}) rotate({f(w)}) scale({s})"' if (w or s != 1) else f'transform="translate({f(x)} {f(y)})"'
    if art == "oben":
        return f'<g {t}><circle r="17"/><circle r="8.5" fill="{DELLE}" stroke-width="1.2"/></g>'
    if art == "schraeg":
        return f'<g {t}><ellipse rx="17" ry="10.5"/><ellipse rx="8.5" ry="4.6" fill="{DELLE}" stroke-width="1.2"/></g>'
    return f'<path {t} d="{SEITE}"/>'


def rote_gruppe(inhalt, gid=None):
    i = f' id="{gid}"' if gid else ""
    return f'<g{i} fill="{ROT}" stroke="{ROT_L}" stroke-width="2" stroke-linejoin="round">{inhalt}</g>'


def weisses(x, y, kern, r=29):
    """Weißes Blutkörperchen, leicht unrund, mit Zellkern."""
    rand = blob(x, y, r, r * 0.96, 0.035, 0.03, 0.7 + x, 14)
    kerne = {
        "rund": f'<circle cx="{f(x + 2)}" cy="{f(y + 1)}" r="{f(r * 0.6)}"/>',
        "bohne": f'<path d="M{f(x - 15)} {f(y + 8)} C{f(x - 22)} {f(y - 12)} {f(x + 4)} {f(y - 22)} {f(x + 16)} {f(y - 8)} C{f(x + 22)} {f(y)} {f(x + 14)} {f(y + 8)} {f(x + 8)} {f(y + 2)} C{f(x + 2)} {f(y - 5)} {f(x - 3)} {f(y)} {f(x - 2)} {f(y + 8)} C{f(x - 1)} {f(y + 17)} {f(x - 12)} {f(y + 17)} {f(x - 15)} {f(y + 8)} Z"/>',
        "lappen": f'<path d="M{f(x - 13)} {f(y - 6)} L{f(x)} {f(y + 9)} L{f(x + 13)} {f(y - 5)}" fill="none" stroke-width="3"/><ellipse cx="{f(x - 13)}" cy="{f(y - 6)}" rx="8" ry="9.5"/><ellipse cx="{f(x)}" cy="{f(y + 10)}" rx="9" ry="7.5"/><ellipse cx="{f(x + 13)}" cy="{f(y - 5)}" rx="8" ry="9.5"/>',
    }
    return f'<path d="{rand}" fill="{WEISS}" stroke-width="2.2"/><g fill="{WEISS_K}" stroke-width="1.6">{kerne[kern]}</g>'


def plaettchen(x, y, n):
    formen = [
        "M-6 -2 L-2 -5.5 L4 -4 L6.5 0 L3 4.5 L-3 5 L-6.5 2 Z",
        "M-5.5 0 L-3 -4.5 L1.5 -3 L5.5 -4.5 L6 1.5 L1 5 L-4 4 Z",
        "M-6.5 -1 L-1 -4.5 L5 -3 L4 1 L6 4 L-1 5 L-5 3.5 Z",
    ]
    return f'<path transform="translate({f(x)} {f(y)}) rotate({n * 47 % 360})" d="{formen[n % 3]}"/>'


def blob(cx, cy, rx, ry, a, b, ph, n=20, inset=0):
    """Geschlossene, leicht unrunde Form als glatter Pfad (Catmull-Rom zu Bézier)."""
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        k = 1 + a * math.cos(2 * t + ph) + b * math.cos(3 * t + 1.7 * ph)
        pts.append((cx + (rx * k - inset) * math.cos(t), cy + (ry * k - inset) * math.sin(t)))
    d = f"M{f(pts[0][0])} {f(pts[0][1])}"
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}"
    return d + " Z"


def gefaess_hintergrund(h, oben, unten, dicke=26, gid_plasma=None):
    """Längsschnitt: Wand oben/unten (eine Zellschicht angedeutet), dazwischen Plasma."""
    pid = f' id="{gid_plasma}"' if gid_plasma else ""
    o = [f'<rect width="640" height="{h}" fill="{BG}"/>']
    wellen = ""
    for i, (wx, wy) in enumerate([(70, oben + 30), (330, oben + 22), (560, oben + 60), (120, unten - 28), (400, unten - 20), (250, (oben + unten) / 2 + 8)]):
        wellen += f"M{wx} {f(wy)} q8 -5 16 0 t16 0 t16 0 "
    o.append(
        f'<g{pid}><rect y="{oben}" width="640" height="{unten - oben}" fill="{PLASMA}"/>'
        f'<path d="{wellen.strip()}" fill="none" stroke="#9a7d14" stroke-width="1.5" stroke-linecap="round"/></g>'
    )
    wand = ""
    for y0 in (oben - dicke, unten):
        wand += f'<rect x="-5" y="{y0}" width="650" height="{dicke}"/>'
        ver = 20 if y0 < oben else 62
        zellen = "".join(f"M{x} {y0} v{dicke} " for x in range(ver, 640, 88))
        wand += f'<path d="{zellen.strip()}" stroke-width="1.5" fill="none"/>'
        ky = y0 + dicke / 2
        wand += "".join(f'<ellipse cx="{x + 44}" cy="{f(ky)}" rx="13" ry="4.5" fill="{KERN_W}" stroke-width="1.2"/>' for x in range(ver, 600, 88))
    o.append(f'<g id="gefaesswand" fill="{WAND}" stroke="{WAND_L}" stroke-width="2.5">{wand}</g>')
    return o


# ---------- 1 Blutbestandteile ----------
def bild_blut():
    oben, unten = 56, 304
    o = gefaess_hintergrund(360, oben, unten, gid_plasma="plasma")
    weiss = [(150, 128, "lappen"), (432, 222, "rund"), (566, 122, "bohne")]
    platt = [(92, 214), (236, 92), (318, 250), (372, 128), (498, 172), (528, 268), (196, 268), (60, 96)]
    frei = [(300, 150, 34)]  # freie Plasma-Stelle für den Marker
    rnd = random.Random(7)
    belegt = [(x, y, 33) for x, y, _ in weiss] + [(x, y, 10) for x, y in platt] + frei
    rote = []
    arten = ["oben", "seite", "schraeg", "oben", "schraeg", "seite", "oben"]
    versuche = 0
    while len(rote) < 30 and versuche < 6000:
        versuche += 1
        x, y = rnd.uniform(-6, 646), rnd.uniform(oben + 16, unten - 16)
        if all(math.hypot(x - bx, y - by) > br + 20 for bx, by, br in belegt):
            art = arten[len(rote) % len(arten)]
            rote.append(rotes(x, y, art, 0 if art == "oben" else rnd.uniform(-80, 80)))
            belegt.append((x, y, 18))
            if len(rote) == 1:
                print("   erstes rotes Blutkörperchen bei", f(x), f(y))
    print("   rote Blutkörperchen:", len(rote))
    o.append(rote_gruppe("".join(rote), "rote-blutkoerperchen"))
    o.append(f'<g id="weisse-blutkoerperchen" stroke="{WEISS_L}" stroke-linejoin="round">' + "".join(weisses(*w) for w in weiss) + "</g>")
    o.append(f'<g id="blutplaettchen" fill="{PLATT}" stroke="{PLATT_L}" stroke-width="1.8" stroke-linejoin="round">' + "".join(plaettchen(x, y, i) for i, (x, y) in enumerate(platt)) + "</g>")
    svg(
        "blut-bestandteile.svg", 640, 360,
        "Die Bestandteile des Blutes: Blutplasma, rote Blutkörperchen, weiße Blutkörperchen und Blutplättchen in einem Blutgefäß",
        "Ein Blutgefäß ist der Länge nach aufgeschnitten. Oben und unten liegt die rosa Gefäßwand. Dazwischen fließt das blassgelbe Blutplasma, eine Flüssigkeit. Darin schwimmen sehr viele rote Blutkörperchen: rote Scheiben ohne Zellkern, in der Mitte eingedellt, von oben rund mit heller Delle, von der Seite wie eine Hantel. Drei weiße Blutkörperchen sind größer, rundlich, hell grau-lila und haben einen dunkleren Zellkern. Die Blutplättchen sind sehr kleine, eckige, orange Stückchen.",
        "  " + "\n  ".join(o),
    )


# ---------- 2 Blutgefäße ----------
BLUT = "#e9a3a0"
AUSSEN = "#f6dccf"
MUSKEL = "#dc8a90"
INNEN = "#fbeae4"


def bild_gefaesse():
    o = [f'<rect width="640" height="400" fill="{BG}"/>']
    st = f'stroke="{WAND_L}" stroke-width="2.5" stroke-linejoin="round"'
    ring = f'fill="none" stroke="{WAND_L}" stroke-width="1.6" stroke-dasharray="7 5"'
    cy, ly = 108, 292
    # Arterie
    a = f'<g id="arterie" {st}>'
    a += f'<g id="arterie-quer"><circle cx="110" cy="{cy}" r="74" fill="{AUSSEN}"/><circle cx="110" cy="{cy}" r="63" fill="{MUSKEL}"/>'
    a += f'<circle cx="110" cy="{cy}" r="55" {ring}/><circle cx="110" cy="{cy}" r="46" {ring}/>'
    a += f'<circle cx="110" cy="{cy}" r="38" fill="{INNEN}"/><circle cx="110" cy="{cy}" r="30" fill="{BLUT}"/></g>'
    x1, x2 = 18, 186
    a += '<g id="arterie-laengs">'
    for hh, fill in ((56, AUSSEN), (47, MUSKEL), (27, INNEN), (20, BLUT)):
        a += f'<rect x="{x1}" y="{ly - hh}" width="{x2 - x1}" height="{2 * hh}" fill="{fill}" stroke="none"/>'
        a += f'<path d="M{x1} {ly - hh} H{x2} M{x1} {ly + hh} H{x2}" fill="none"/>'
    for yy in (ly - 40, ly - 33, ly + 33, ly + 40):
        a += f'<path d="M{x1 + 3} {yy} H{x2 - 2}" {ring}/>'
    a += pfeil(166, ly, 40, ly, O2ARM_L, 5, 9) + "</g></g>"
    o.append(a)
    # Herz-Zeichen zwischen Arterie und Vene (zeigt, wo das Herz liegt)
    o.append(
        f'<g id="herz-zeichen" transform="translate(218 {ly})"><path d="M0 17 C-26 0 -19 -19 -9 -19 C-4 -19 -1 -16 0 -11 C1 -16 4 -19 9 -19 C19 -19 26 0 0 17 Z" fill="#e3b5e3" stroke="#6b1a6b" stroke-width="3" stroke-linejoin="round"/>'
        f'<path d="M-9 -8 L5 6 M-1 -12 L11 0 M-13 0 L-1 12" stroke="#6b1a6b" stroke-width="1.3" fill="none"/></g>'
    )
    # Vene
    v = f'<g id="vene" {st}>'
    vx = 330
    v += '<g id="vene-quer">'
    for inset, fill in ((0, AUSSEN), (6, MUSKEL), (13, INNEN), (17, BLUT)):
        v += f'<path d="{blob(vx, cy, 76, 66, 0.05, 0.04, 1.1, 22, inset)}" fill="{fill}"/>'
    v += f'<path d="{blob(vx, cy, 76, 66, 0.05, 0.04, 1.1, 22, 9.5)}" {ring}/></g>'
    x1, x2 = 250, 418
    v += '<g id="vene-laengs">'
    for hh, fill in ((56, AUSSEN), (50, MUSKEL), (44, INNEN), (40, BLUT)):
        v += f'<rect x="{x1}" y="{ly - hh}" width="{x2 - x1}" height="{2 * hh}" fill="{fill}" stroke="none"/>'
        v += f'<path d="M{x1} {ly - hh} H{x2} M{x1} {ly + hh} H{x2}" fill="none"/>'
    for yy in (ly - 47, ly + 47):
        v += f'<path d="M{x1 + 3} {yy} H{x2 - 2}" {ring}/>'
    # Taschenklappe: zwei Taschen, in Strömungsrichtung (nach links) geöffnet
    kl = ""
    for s in (-1, 1):
        w = ly + s * 40
        kl += f'<path d="M358 {w} C340 {w - s * 8} 318 {w - s * 22} 304 {w - s * 31} C310 {w - s * 16} 316 {w - s * 6} 322 {w} Z" fill="{INNEN}"/>'
    v += f'<g id="venenklappe" stroke-width="2.5">{kl}</g>'
    v += pfeil(404, ly, 264, ly, O2ARM_L, 5, 9) + "</g></g>"
    o.append(v)
    # Kapillare (stark vergrößert: Lupe)
    kx = 545
    k = f'<g id="kapillare" {st}>'
    k += f'<g id="lupe"><path d="M{kx + 37} {cy + 37} L{kx + 62} {cy + 62}" stroke="#444" stroke-width="11" stroke-linecap="round"/><circle cx="{kx}" cy="{cy}" r="52" fill="#fff" stroke="#444" stroke-width="5"/></g>'
    k += f'<g id="kapillare-quer"><circle cx="{kx}" cy="{cy}" r="25" fill="{WAND}"/><ellipse cx="{kx + 21}" cy="{cy - 15}" rx="9" ry="4.5" transform="rotate(54 {kx + 21} {cy - 15})" fill="{KERN_W}" stroke-width="1.5"/>'
    k += f'<circle cx="{kx}" cy="{cy}" r="19.5" fill="{BLUT}"/><path d="M{kx - 19.5} {cy} h-5.5 M{kx + 19.5} {cy + 3} h5.3" fill="none" stroke-width="1.6"/>'
    k += rote_gruppe(rotes(kx, cy, "oben", 0, 0.94)) + "</g>"
    x1, x2 = 462, 628
    k += '<g id="kapillare-laengs">'
    for hh, fill in ((24, WAND), (18.5, BLUT)):
        k += f'<rect x="{x1}" y="{ly - hh}" width="{x2 - x1}" height="{2 * hh}" fill="{fill}" stroke="none"/>'
        k += f'<path d="M{x1} {ly - hh} H{x2} M{x1} {ly + hh} H{x2}" fill="none"/>'
    k += f'<path d="M500 {ly - 24} v5.5 M590 {ly - 24} v5.5 M540 {ly + 18.5} v5.5 M618 {ly + 18.5} v5.5" fill="none" stroke-width="1.6"/>'
    k += f'<ellipse cx="545" cy="{ly - 23}" rx="13" ry="4.5" fill="{KERN_W}" stroke-width="1.5"/><ellipse cx="580" cy="{ly + 23}" rx="13" ry="4.5" fill="{KERN_W}" stroke-width="1.5"/>'
    zellen = rotes(486, ly, "oben", 0, 0.94) + rotes(524, ly, "schraeg", 68, 0.94) + rotes(560, ly, "oben", 0, 0.94) + rotes(600, ly, "schraeg", -66, 0.94)
    k += rote_gruppe(zellen, "blutkoerperchen")
    k += pfeil(610, ly + 44, 480, ly + 44, O2ARM_L, 5, 9) + "</g></g>"
    o.append(k)
    svg(
        "blutgefaesse.svg", 640, 400,
        "Drei Arten von Blutgefäßen im Querschnitt und im Längsschnitt: Arterie, Vene und Kapillare",
        "Oben sind drei Blutgefäße quer durchgeschnitten, darunter dieselben Gefäße der Länge nach. Links die Arterie: eine dicke Wand aus drei Schichten mit einer breiten Muskelschicht und einer engen, runden Öffnung. In der Mitte die Vene: eine dünne Wand und eine weite, leicht unrunde Öffnung; im Längsschnitt sitzt in der Mitte eine Venenklappe aus zwei Taschen, die sich in Strömungsrichtung öffnet. Rechts unter einer Lupe die Kapillare: Ihre Wand ist nur eine Zellschicht dick und sie ist so eng, dass die roten Blutkörperchen einzeln hintereinander hindurchmüssen. Zwischen Arterie und Vene steht ein kleines Herz-Zeichen. Pfeile zeigen die Strömung: in der Arterie vom Herzen weg, in der Vene zum Herzen hin. Arterie und Vene haben dieselbe Farbe.",
        "  " + "\n  ".join(o),
    )


# ---------- 3 Doppelkreislauf ----------
def halb(p0, p1, p2, p3):
    """Teilt eine kubische Bézierkurve in der Mitte."""
    m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    a, b, c = m(p0, p1), m(p1, p2), m(p2, p3)
    d, e = m(a, b), m(b, c)
    g = m(d, e)
    return (p0, a, d, g), (g, e, c, p3)


def kub(k):
    return f"M{f(k[0][0])} {f(k[0][1])} C{f(k[1][0])} {f(k[1][1])} {f(k[2][0])} {f(k[2][1])} {f(k[3][0])} {f(k[3][1])}"


def eckweg(pts, r=16):
    """Linienzug mit runden Ecken."""
    d = f"M{f(pts[0][0])} {f(pts[0][1])}"
    for i in range(1, len(pts) - 1):
        p, q, n = pts[i - 1], pts[i], pts[i + 1]
        l1, l2 = math.hypot(q[0] - p[0], q[1] - p[1]), math.hypot(n[0] - q[0], n[1] - q[1])
        rr = min(r, l1 / 2, l2 / 2)
        a = (q[0] - (q[0] - p[0]) / l1 * rr, q[1] - (q[1] - p[1]) / l1 * rr)
        b = (q[0] + (n[0] - q[0]) / l2 * rr, q[1] + (n[1] - q[1]) / l2 * rr)
        d += f" L{f(a[0])} {f(a[1])} Q{f(q[0])} {f(q[1])} {f(b[0])} {f(b[1])}"
    return d + f" L{f(pts[-1][0])} {f(pts[-1][1])}"


def bild_kreislauf():
    o = [f'<rect width="640" height="480" fill="{BG}"/>']
    reich = f'fill="none" stroke="{O2REICH}" stroke-linejoin="round"'
    arm = f'fill="none" stroke="{O2ARM}" stroke-linejoin="round"'
    R = lambda x, y, a, g=10: spitze(x, y, math.radians(a), g, O2REICH, O2REICH_L)
    A = lambda x, y, a, g=10: spitze(x, y, math.radians(a), g, O2ARM, O2ARM_L)

    def netz(kurven, erst_reich, breite=4):
        r, a = "", ""
        for k in kurven:
            h1, h2 = halb(*k)
            if erst_reich:
                r += kub(h1) + " "
                a += kub(h2) + " "
            else:
                a += kub(h1) + " "
                r += kub(h2) + " "
        return (
            f'<path d="{a.strip()}" {arm} stroke-width="{breite}" stroke-dasharray="7 4"/>'
            f'<path d="{r.strip()}" {reich} stroke-width="{breite + 0.5}"/>'
        )

    # Lunge
    lx, lo, lu = 92, 160, 330
    lunge = f'<g id="lunge"><path d="M{lx} 146 C150 146 160 200 158 262 C156 322 132 346 {lx} 346 C52 346 28 322 26 262 C24 200 34 146 {lx} 146 Z" fill="#dceefa" stroke="#1f5f8b" stroke-width="3"/>'
    blasen = ""
    for bx, by in [(48, 200), (136, 200), (40, 250), (144, 250), (50, 300), (134, 300), (70, 172), (114, 172), (72, 324), (112, 324), (92, 246)]:
        blasen += f'<circle cx="{bx}" cy="{by}" r="7"/>'
    lunge += f'<g fill="#fff" stroke="#1f5f8b" stroke-width="1.6">{blasen}</g>'
    kurven = [((lx, lu), (lx + d * 1.33, lu - 40), (lx + d * 1.33, lo + 40), (lx, lo)) for d in (-52, -26, 26, 52)]
    lunge += netz(kurven, False) + "</g>"
    o.append(lunge)

    # Körper: zwei Kapillarnetze (Kopf oben, Muskel unten)
    kx1, kx2 = 482, 592
    koerper = '<g id="koerper">'
    for cy, sym in ((158, "kopf"), (346, "muskel")):
        koerper += f'<rect x="{kx1 - 6}" y="{cy - 62}" width="{kx2 - kx1 + 12}" height="124" rx="22" fill="#eef1f7" stroke="#3b3b4f" stroke-width="3"/>'
        kurven = [((kx1, cy), (kx1 + 30, cy + d), (kx2 - 30, cy + d), (kx2, cy)) for d in (-70, -47, 47, 70)]
        koerper += netz(kurven, True)
        mx = (kx1 + kx2) / 2
        if sym == "kopf":
            koerper += (
                f'<g id="kopf-zeichen" fill="#fff" stroke="#3b3b4f" stroke-width="2.5" stroke-linejoin="round">'
                f'<path d="M{mx - 27} {cy + 27} Q{mx - 26} {cy + 13} {mx - 8} {cy + 11} L{mx - 8} {cy + 4} L{mx + 8} {cy + 4} L{mx + 8} {cy + 11} Q{mx + 26} {cy + 13} {mx + 27} {cy + 27} Z"/>'
                f'<ellipse cx="{mx}" cy="{cy - 9}" rx="16" ry="18"/></g>'
            )
        else:
            koerper += (
                f'<g id="muskel-zeichen" transform="translate({mx} {cy})" stroke="#9b2d2d" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round">'
                f'<path d="M-30 14 L-30 0 Q-13 -22 5 -5 L9 -4 L8 -20 Q8 -29 16 -29 L21 -29 Q29 -29 28 -20 L27 15 Q27 24 15 24 L-20 24 Q-30 24 -30 14 Z" fill="#e8a5a0"/>'
                f'<path d="M-22 4 Q-10 -9 2 4 M-20 11 Q-9 2 0 11" fill="none" stroke-width="1.6"/></g>'
            )
    koerper += "</g>"
    o.append(koerper)

    # Gefäße
    vx, hx = 356, 284  # Eintritt Lungenvene / Hohlvene in die Vorhöfe
    o.append(
        f'<g id="lungenvene"><path d="{eckweg([(lx, lo + 2), (lx, 104), (vx, 104), (vx, 170)])}" {reich} stroke-width="9"/>'
        + R(lx, 122, -90) + R(236, 104, 0) + R(vx, 166, 90) + "</g>"
    )
    sx = 456  # Verteiler-Stamm der Aorta
    o.append(
        f'<g id="aorta"><path d="{eckweg([(386, 286), (sx, 286), (sx, 158), (kx1 + 2, 158)])} {eckweg([(sx, 280), (sx, 346), (kx1 + 2, 346)])}" {reich} stroke-width="9"/>'
        + R(436, 286, 0) + R(sx, 214, -90) + R(kx1 + 1, 158, 0) + R(kx1 + 1, 346, 0) + "</g>"
    )
    cx = 618  # Sammel-Stamm der Hohlvene
    o.append(
        f'<g id="hohlvene"><path d="M{hx} 88 V120" stroke="{BG}" stroke-width="17" fill="none"/>'
        f'<path d="{eckweg([(kx2 - 2, 346), (cx, 346), (cx, 56), (hx, 56), (hx, 170)])} {eckweg([(kx2 - 2, 158), (cx, 158), (cx, 150)], 10)}" {arm} stroke-width="7" stroke-dasharray="14 6"/>'
        + A(cx, 250, -90) + A(446, 56, 180) + A(hx, 166, 90) + "</g>"
    )
    o.append(
        f'<g id="lungenarterie"><path d="{eckweg([(254, 286), (208, 286), (208, 392), (lx, 392), (lx, lu - 2)])}" {arm} stroke-width="7" stroke-dasharray="14 6"/>'
        + A(208, 346, 90) + A(144, 392, 180) + A(lx, lu - 6, -90) + "</g>"
    )

    # Herz: vier Räume, von vorn gesehen (rechts im Bild = linke Körperseite)
    umriss = "M250 190 Q250 166 274 166 H366 Q390 166 390 190 V268 Q390 322 330 341 Q320 344 310 341 Q250 322 250 268 Z"
    herz = '<g id="herz">'
    felder = [
        ("rechter-vorhof", 240, 160, 80, 72, "#ecd3e2"),
        ("rechte-kammer", 240, 232, 80, 120, "#ecd3e2"),
        ("linker-vorhof", 320, 160, 80, 72, "#fbd9d3"),
        ("linke-kammer", 320, 232, 80, 120, "#fbd9d3"),
    ]
    for fid, x, y, w, h, fill in felder:
        herz += f'<rect id="{fid}" x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" clip-path="url(#herzform)"/>'
    herz += f'<path d="{umriss}" fill="none" stroke="#6b1a6b" stroke-width="5" stroke-linejoin="round"/>'
    herz += '<path id="scheidewand" d="M320 166 V342" stroke="#6b1a6b" stroke-width="9" fill="none"/>'
    herz += '<path d="M250 232 H268 M300 232 H320 M320 232 H340 M372 232 H390" stroke="#6b1a6b" stroke-width="4" stroke-linecap="round" fill="none"/>'
    herz += pfeil(284, 200, 284, 272, O2ARM_L, 4, 7) + pfeil(356, 200, 356, 272, O2REICH_L, 4, 7)
    herz += pfeil(292, 300, 262, 290, O2ARM_L, 4, 7) + pfeil(348, 300, 378, 290, O2REICH_L, 4, 7)
    herz += "</g>"
    o.append(herz)
    svg(
        "doppelkreislauf.svg", 640, 480,
        "Der doppelte Blutkreislauf: Das Blut fließt wie auf einer liegenden Acht vom Herzen durch den Körper, zurück zum Herzen, durch die Lunge und wieder zum Herzen",
        "Schema. In der Mitte liegt das Herz, von vorn gesehen, mit vier Räumen: oben die beiden Vorhöfe, unten die beiden Kammern, dazwischen eine dicke Scheidewand. Die rechte Herzhälfte liegt links im Bild. Links ist die Lunge mit einem Netz feiner Gefäße, rechts der Körper mit zwei Netzen, eines mit einem Kopf-Zeichen und eines mit einem Muskel-Zeichen. Sauerstoffreiches Blut ist hellrot und durchgezogen gezeichnet, sauerstoffarmes dunkel und gestrichelt. Pfeilspitzen zeigen den Weg: aus der linken Kammer durch die Aorta in den Körper, dunkel und gestrichelt durch die Hohlvene in den rechten Vorhof und die rechte Kammer, durch die Lungenarterie in die Lunge, von dort hellrot durch die Lungenvene in den linken Vorhof und die linke Kammer. Über dem Herzen kreuzen sich Hohlvene und Lungenvene.",
        "  " + "\n  ".join(o),
        f'    <clipPath id="herzform"><path d="{umriss}"/></clipPath>',
    )


# ---------- 4 Szene Blut ----------
def bild_szene_blut():
    oben, unten = 44, 300
    o = gefaess_hintergrund(340, oben, unten, dicke=24)
    rnd = random.Random(21)
    belegt = [(250, 200, 92), (425, 150, 70), (250, 110, 60)]
    rote, arten = [], ["oben", "schraeg", "seite", "schraeg", "oben", "seite"]
    v = 0
    while len(rote) < 15 and v < 5000:
        v += 1
        x, y = rnd.uniform(-6, 646), rnd.uniform(oben + 16, unten - 16)
        if all(math.hypot(x - bx, y - by) > br + 22 for bx, by, br in belegt):
            art = arten[len(rote) % len(arten)]
            rote.append(rotes(x, y, art, 0 if art == "oben" else rnd.uniform(-70, 70)))
            belegt.append((x, y, 18))
    o.append(rote_gruppe("".join(rote), "rote-blutkoerperchen"))
    # Strömungsstriche hinter den beiden Teilchen
    o.append('<path d="M96 150 h40 M82 176 h34 M104 226 h36 M318 124 h30 M306 150 h36 M322 178 h28" fill="none" stroke="#9a7d14" stroke-width="2.5" stroke-linecap="round"/>')
    # großes rotes Blutkörperchen als Reittier
    o.append(rote_gruppe(f'<g transform="translate(250 212) rotate(-6)"><ellipse rx="86" ry="40" stroke-width="3"/><ellipse cx="0" cy="-4" rx="46" ry="17" fill="{DELLE}" stroke-width="2"/></g>', "reit-blutkoerperchen"))
    o.append('<use href="#teilchen-sauerstoff" transform="translate(206,117) rotate(6 18 16) scale(2.5)"/>')
    o.append('<use href="#teilchen" transform="translate(382,108) rotate(-6 18 16) scale(2.5)"/>')
    svg(
        "klasse-6b-blut.svg", 640, 340,
        "Im Blutstrom: Das blaue Sauerstoff-Teilchen reitet auf einem roten Blutkörperchen, das goldbraune Nährstoff-Teilchen schwimmt daneben im Blutplasma",
        "Ein Blutgefäß ist der Länge nach aufgeschnitten, oben und unten die rosa Gefäßwand, dazwischen das blassgelbe Blutplasma mit roten Blutkörperchen. In der Mitte sitzt das blaue Sauerstoff-Teilchen huckepack auf einem großen roten Blutkörperchen. Rechts daneben schwimmt das goldbraune Nährstoff-Teilchen frei im Plasma. Beide sind einander zugeneigt und lächeln. Kurze Striche hinter ihnen zeigen, dass der Blutstrom sie mitnimmt.",
        "  " + "\n  ".join(o),
        figuren_defs("teilchen", "teilchen-sauerstoff"),
    )


# ---------- 5 Puls tasten ----------
def bild_puls():
    o = [f'<rect width="400" height="300" fill="{BG}"/>']

    def glieder(teile, d_flaeche=None):
        """Finger als dicke Linien; erst alle Umrisse, dann alle Flächen: Teile verschmelzen."""
        s = ""
        if d_flaeche:
            s += f'<path d="{d_flaeche}" fill="{HAUT}" stroke="{HAUT_L}" stroke-width="4" stroke-linejoin="round"/>'
        for x1, y1, x2, y2, w in teile:
            s += f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{HAUT_L}" stroke-width="{w + 4}" stroke-linecap="round" fill="none"/>'
        if d_flaeche:
            s += f'<path d="{d_flaeche}" fill="{HAUT}"/>'
        for x1, y1, x2, y2, w in teile:
            s += f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{HAUT}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
        return s

    # Unterarm mit Hand, Handfläche nach oben, Daumen oben im Bild
    arm = "M-6 84 C70 90 150 100 212 108 C226 100 246 96 262 100 L300 106 L300 197 C270 206 236 200 214 192 C150 200 70 208 -6 216 Z"
    finger = [(292, 117, 374, 112, 22), (292, 141.5, 382, 140, 22), (292, 165.5, 372, 170, 21), (292, 187.5, 350, 198, 18), (254, 112, 302, 66, 24)]
    hg = f'<g id="handgelenk">{glieder(finger, arm)}'
    hg += (
        f'<g fill="none" stroke="{HAUT_L}" stroke-width="1.8" stroke-linecap="round">'
        '<path d="M216 113 Q209 150 217 188"/>'  # Handgelenkfalte
        '<path d="M286 108 Q246 122 228 162"/><path d="M298 152 Q268 150 250 184"/><path d="M298 128 Q280 132 268 146"/>'  # Handlinien
        '<path d="M319 106 l1 20 M346 105 l1 20 M321 131 l0 21 M351 130 l0 21 M319 156 l-1 20 M346 158 l-1 20 M313 181 l-2 16 M333 185 l-2 16 M270 85 l15 16"/>'  # Fingerfalten
        "</g>"
    )
    # Schlagader unter der Haut (angedeutet) und die Stelle, an der man den Puls fühlt
    hg += '<path id="schlagader" d="M24 108 C90 114 140 119 180 124" fill="none" stroke="#8f1d1d" stroke-width="2.5" stroke-dasharray="7 5" stroke-linecap="round"/>'
    hg += '<ellipse id="pulsstelle" cx="180" cy="128" rx="29" ry="14" fill="#ef9484" stroke="#8f1d1d" stroke-width="2.5"/>'
    hg += "</g>"
    o.append(hg)
    # die andere Hand kommt von oben: Zeige- und Mittelfinger liegen auf der Pulsstelle
    ruecken = "M132 -8 L132 22 Q134 50 156 52 L238 52 Q254 48 254 22 L254 -8 Z"
    fi = [(168, 40, 168, 124, 21), (192, 40, 192, 128, 21), (216, 44, 216, 62, 20), (238, 40, 238, 54, 18), (140, 26, 132, 66, 20)]
    hand2 = f'<g id="finger">{glieder(fi, ruecken)}'
    hand2 += (
        f'<g fill="#f6dcc3" stroke="{HAUT_L}" stroke-width="1.6"><rect x="161" y="113" width="14" height="18" rx="6"/><rect x="185" y="117" width="14" height="18" rx="6"/></g>'
        f'<g fill="none" stroke="{HAUT_L}" stroke-width="1.8" stroke-linecap="round"><path d="M161 80 q7 -4 14 0 M185 82 q7 -4 14 0 M161 86 q7 -4 14 0 M185 88 q7 -4 14 0 M162 44 q6 -5 12 0 M186 44 q6 -5 12 0"/></g>'
    )
    hand2 += "</g>"
    o.append(hand2)
    # Klopf-Zeichen: Bögen, die von der Pulsstelle ausgehen
    boegen = ""
    for r in (24, 33, 42):
        x1, y1 = 180 + r * math.cos(math.radians(152)), 132 + r * 0.8 * math.sin(math.radians(152))
        x2, y2 = 180 + r * math.cos(math.radians(28)), 132 + r * 0.8 * math.sin(math.radians(28))
        boegen += f"M{f(x1)} {f(y1)} A{r} {f(r * 0.8)} 0 0 0 {f(x2)} {f(y2)} "
    o.append(f'<path id="klopfen" d="{boegen.strip()}" fill="none" stroke="#8f1d1d" stroke-width="2.6" stroke-linecap="round"/>')
    svg(
        "pulstasten.svg", 400, 300,
        "Puls fühlen: Zeige- und Mittelfinger liegen auf der Innenseite des Handgelenks, auf der Seite des Daumens",
        "Zeichnung von oben. Ein Unterarm liegt quer im Bild, die Handfläche zeigt nach oben, der Daumen nach oben im Bild. Von oben kommt die andere Hand; ihr Zeigefinger und ihr Mittelfinger liegen leicht auf der Innenseite des Handgelenks, auf der Seite des Daumens. Unter den Fingerkuppen ist die Stelle rötlich markiert, an der man den Puls fühlt. Eine gestrichelte Linie deutet die Schlagader unter der Haut an. Kleine Bögen zeigen das Klopfen.",
        "  " + "\n  ".join(o),
    )


# ---------- 6 Szene Puls ----------
def bild_szene_puls():
    quelle = (BILDER / "klasse-6b-atmen.svg").read_text(encoding="utf8")
    hintergrund = quelle.split("<!-- Hintergrund: Himmel, Rasen, Laufbahn, Sandplatz -->")[1].split("<!-- Schatten -->")[0].strip("\n")
    o = ["<!-- Hintergrund wie klasse-6b-atmen.svg -->", hintergrund.strip()]
    # Schatten
    o.append('<g fill="#000" fill-opacity="0.13"><ellipse cx="88" cy="318" rx="46" ry="6"/><ellipse cx="372" cy="328" rx="196" ry="6"/></g>')
    # Bank: Lehne und Pfosten hinter den Kindern
    o.append('<g id="bank-hinten" stroke="#333" stroke-width="2" stroke-linejoin="round"><path d="M196 236 h12 v56 h-12 Z M536 236 h12 v56 h-12 Z" fill="#a9713f"/><rect x="180" y="228" width="384" height="20" rx="3" fill="#c08850"/></g>')
    o.append('<use href="#lehrerin-berg" transform="translate(40,152) scale(.92)"/>')
    # Frau Bergs erhobener Arm mit Stoppuhr (ohne Ziffern)
    o.append(
        '<g id="stoppuhr-arm" stroke="#333" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">'
        '<path d="M112 258 L146 218" stroke-width="16"/><path d="M112 258 L146 218" stroke="#2c4a7c" stroke-width="12"/>'
        '<ellipse cx="151" cy="210" rx="9" ry="8" fill="#8a5a3c"/>'
        '<rect x="147" y="162" width="8" height="9" rx="1.5" fill="#bdbdbd"/><path d="M162 170 l5 -5" stroke-width="4"/>'
        '<circle cx="151" cy="188" r="18" fill="#fff" stroke-width="2.5"/><circle cx="151" cy="188" r="18" fill="none" stroke="#d33a2c" stroke-width="1.5" stroke-dasharray="1.5 7.92" transform="rotate(-92 151 188)"/>'
        '<path d="M151 173 v4 M151 199 v4 M136 188 h4 M162 188 h4" stroke-width="1.8"/>'
        '<path d="M151 188 L159 178" stroke="#d33a2c" stroke-width="2.4"/><circle cx="151" cy="188" r="2" fill="#333"/></g>'
    )

    def puls_arme(tx, haut, dunkel):
        return (
            f'<g transform="translate({tx},160) scale(.8)" stroke="#333" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M22 112 Q13 134 28 152 M78 112 Q89 132 78 146" fill="none" stroke="{dunkel}" stroke-width="3"/>'
            f'<path d="M29 151 L40 122" stroke-width="13" fill="none"/><path d="M29 151 L40 122" stroke="{haut}" stroke-width="9" fill="none"/>'
            f'<ellipse cx="43" cy="110" rx="7" ry="9" transform="rotate(18 43 110)" fill="{haut}"/>'
            f'<path d="M77 146 L60 130" stroke-width="13" fill="none"/><path d="M77 146 L60 130" stroke="{haut}" stroke-width="9" fill="none"/>'
            f'<path d="M54 124 L41 120 M54 129 L42 126" stroke-width="7.5" fill="none"/>'
            f'<ellipse cx="57" cy="127" rx="7.5" ry="7" fill="{haut}"/>'
            f'<path d="M54 124 L41 120 M54 129 L42 126" stroke="{haut}" stroke-width="3.8" fill="none"/></g>'
        )

    o.append('<use href="#kind-selin" transform="translate(206,160) scale(.8)"/>' + puls_arme(206, "#d9a67a", "#9c4310"))
    o.append('<use href="#kind-jona" transform="translate(302,160) scale(.8)"/>' + puls_arme(302, "#f3d2b3", "#17603a"))
    o.append('<use href="#kind-mia" transform="translate(446,160) scale(.8)"/>')
    o.append('<use href="#teilchen-sauerstoff" transform="translate(503,216) scale(.8)"/>')
    # Bank: Sitzfläche und Beine vor den Kindern
    o.append('<g id="bank-vorn" stroke="#333" stroke-width="2" stroke-linejoin="round"><path d="M198 302 h12 v24 h-12 Z M534 302 h12 v24 h-12 Z" fill="#a9713f"/><rect x="172" y="286" width="400" height="18" rx="3" fill="#c08850"/><path d="M176 295 H568" stroke-width="1.2" stroke="#7a4e22" fill="none"/></g>')
    o.append('<use href="#pylon" transform="translate(604,294) scale(.9)"/>')
    svg(
        "klasse-6b-puls.svg", 640, 340,
        "Sporttag: Selin und Jona sitzen auf einer Bank und fühlen ihren Puls, Frau Berg hält eine Stoppuhr hoch, neben ihnen sitzt Mia mit dem Sauerstoff-Teilchen auf der Schulter",
        "Sportplatz mit Rasen, roter Laufbahn, hellem Sandplatz und Pylonen. Links steht Frau Berg und hält eine Stoppuhr ohne Ziffern hoch. Auf einer Holzbank sitzen Selin im orangen und Jona im grünen Shirt nebeneinander. Beide halten einen Unterarm hoch und legen zwei Finger der anderen Hand an das Handgelenk. Etwas weiter rechts auf der Bank sitzt Mia im gelben Shirt. Auf ihrer Schulter sitzt das kleine blaue Sauerstoff-Teilchen und lächelt.",
        "  " + "\n  ".join(o),
        figuren_defs("kind-jona", "kind-selin", "kind-mia", "lehrerin-berg", "teilchen-sauerstoff", "pylon"),
    )


if __name__ == "__main__":
    bild_blut()
    bild_gefaesse()
    bild_kreislauf()
    bild_szene_blut()
    bild_puls()
    bild_szene_puls()
