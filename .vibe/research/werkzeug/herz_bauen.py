#!/usr/bin/env python3
"""Baut src/models/herz.glb aus BodyParts3D (BP3D 4.0, obj_99, CC BY 4.0).

Aufruf (numpy, fast-simplification):
  python3 -I herz_bauen.py <pylib> <partof-obj-Ordner> <isa-obj-Ordner> <partof_element_parts.txt> <ziel.glb>

<partof-obj-Ordner> entpacktes partof_BP3D_4.0_obj_99, <isa-obj-Ordner> entpacktes isa_BP3D_4.0_obj_99 (nur FJ2428.obj
wird daraus gelesen: "wall of ventricle", FMA13884 - die Kammerwand fehlt im partof-Archiv). Nichts daraus wird ausgeführt.

Der Datensatz liefert die vier Herzräume als eigene Körper ("cavity of ...", der Blutraum), die Wände der Vorhöfe,
die Wand der Kammern (beide Kammern in einem Stück, mit Scheidewand) und alle vier Klappen als Segel/Taschen.
Knoten: siehe TEILE unten; dazu vier leere Knoten Punkt_<Klappe> (nur Ort, siehe PUNKTE). Die großen Gefäße sind unten bzw. hinten gerade abgeschnitten (SCHNITT), von
Lungenarterien und Lungenvenen nur die Stücke außerhalb der Lunge.
Achsen: (x, z, -y) mal 0,001 (Meter, y oben, Blick von vorn entlang -z).
"""
import sys

sys.path.insert(0, sys.argv[1])
import collections
import json
import os
import struct

import numpy as np
import fast_simplification

OBJ, ISA, PARTS, OUT = sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]


def lies_obj(fj):
    ordner = ISA if fj in NUR_ISA else OBJ
    v, f = [], []
    with open(os.path.join(ordner, fj + ".obj"), encoding="utf8", errors="replace") as fh:
        for line in fh:
            if line.startswith("v "):
                v.append([float(t) for t in line.split()[1:4]])
            elif line.startswith("f "):
                idx = [int(t.split("/")[0]) - 1 for t in line.split()[1:]]
                for i in range(1, len(idx) - 1):
                    f.append([idx[0], idx[i], idx[i + 1]])
    return np.array(v, dtype=np.float64), np.array(f, dtype=np.int64)


def fuege(fjs):
    vs, fs, n = [], [], 0
    for fj in sorted(fjs):
        v, f = lies_obj(fj)
        vs.append(v)
        fs.append(f + n)
        n += len(v)
    return np.vstack(vs), np.vstack(fs)


def vereinfache(v, f, ziel):
    if len(f) <= ziel:
        return v, f
    v2, f2 = fast_simplification.simplify(v.astype(np.float32), f.astype(np.int32), target_count=ziel, agg=5)
    return v2.astype(np.float64), f2.astype(np.int64)


def glaetten(v, f, runden=8, lam=0.5, mu=-0.53):
    """Taubin-Glättung."""
    n = len(v)
    kanten = np.vstack([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]])
    kanten = np.vstack([kanten, kanten[:, ::-1]])
    grad = np.bincount(kanten[:, 0], minlength=n).astype(np.float64)
    grad[grad == 0] = 1
    for _ in range(runden):
        for faktor in (lam, mu):
            summe = np.zeros_like(v)
            np.add.at(summe, kanten[:, 0], v[kanten[:, 1]])
            v = v + faktor * (summe / grad[:, None] - v)
    return v


def aufraeumen(v, f):
    """Doppelte Punkte verbinden, entartete Dreiecke weg, unbenutzte Punkte weg."""
    _, erster, rueck = np.unique(np.round(v, 3), axis=0, return_index=True, return_inverse=True)
    v, f = v[erster], rueck.reshape(-1)[f]
    f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])]
    benutzt = np.unique(f)
    neu = np.full(len(v), -1)
    neu[benutzt] = np.arange(len(benutzt))
    return v[benutzt], neu[f]


def volumen(v, f):
    a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
    return float(np.einsum("ij,ij->i", a, np.cross(b, c)).sum() / 6)


def normalen(v, f):
    fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
    n = np.zeros_like(v)
    for k in range(3):
        np.add.at(n, f[:, k], fn)
    laenge = np.linalg.norm(n, axis=1)
    n[laenge == 0] = [0, 1, 0]
    laenge[laenge == 0] = 1
    return n / laenge[:, None]


def farbe(hexa, alpha=1.0):
    return [round((int(hexa[i : i + 2], 16) / 255) ** 2.2, 4) for i in (1, 3, 5)] + [alpha]



NUR_ISA = {"FJ2428"}
# Knoten: (Elemente oder FMA-Konzepte, Stoff, Ziel-Dreiecke, Schnitt: nur was über dieser Höhe z in mm liegt)
TEILE = [
    ("Rechter_Vorhof", ["FMA11359"], "Rechter_Vorhof", 2400, None),
    ("Rechte_Kammer", ["FMA9291"], "Rechte_Kammer", 2400, None),
    ("Linker_Vorhof", ["FMA9465"], "Linker_Vorhof", 2400, None),
    ("Linke_Kammer", ["FMA9466"], "Linke_Kammer", 2400, None),
    ("Segelklappe_rechts", ["FMA7234"], "Klappe", 3000, None),
    ("Segelklappe_links", ["FJ2420", "FJ2432"], "Klappe", 2600, None),  # FMA7235 ohne die Taschen der Aortenklappe
    ("Taschenklappe_Lungenarterie", ["FMA7246"], "Klappe", 1800, None),
    ("Taschenklappe_Aorta", ["FMA7236"], "Klappe", 1500, None),
    ("Aorta", ["FMA3736", "FMA3768", "FJ1931"], "Aorta", 3000, 1236.0),
    ("Lungenarterie", ["FMA8612", "FJ3019", "FJ2924"], "Lungenarterie", 3500, None),
    ("Lungenvenen", ["FJ3040", "FJ3020", "FJ2944", "FJ2950", "FJ2955", "FJ2925", "FJ2933"], "Lungenvenen", 2600, None),
    ("Obere_Hohlvene", ["FMA4720"], "Hohlvene", 800, None),
    ("Untere_Hohlvene", ["FJ3441"], "Hohlvene", 1000, 1160.0),
    ("Herzmuskel", ["FJ2428", "FMA9531", "FMA9457"], "Herzmuskel", 20000, None),
]
# Leere Knoten "Punkt_<Klappe>": der Punkt der Klappe, der dieser Stelle ihrer Box am nächsten liegt (Anteil x von
# Körper-rechts nach links, Anteil y von unten nach oben, Tiefe Mitte). Bei den Segelklappen oben, bei den Segeln
# (unten hängen die Sehnenfäden); bei den Taschenklappen auseinander, damit sich die Marker von vorn nicht decken.
PUNKTE = {
    "Segelklappe_rechts": (0.4, 0.85),
    "Segelklappe_links": (0.5, 0.85),
    "Taschenklappe_Lungenarterie": (0.5, 0.5),
    "Taschenklappe_Aorta": (0.2, 0.3),
}
STOFFE = {
    "Rechter_Vorhof": ("#6b3a8a", 1.0),
    "Rechte_Kammer": ("#8c2f5a", 1.0),
    "Linker_Vorhof": ("#ee7b62", 1.0),
    "Linke_Kammer": ("#d94a3d", 1.0),
    "Klappe": ("#f6e7b8", 1.0),
    "Aorta": ("#c9342b", 1.0),
    "Lungenarterie": ("#5a58b4", 1.0),
    "Lungenvenen": ("#e2604f", 1.0),
    "Hohlvene": ("#7d4aa6", 1.0),
    "Herzmuskel": ("#e3b5b0", 0.45),
}


def schneide(v, f, ab):
    """Nur was über z = ab liegt; gerader Schnittrand."""
    f = f[(v[f][:, :, 2] >= ab).any(axis=1)]
    v = v.copy()
    v[:, 2] = np.maximum(v[:, 2], ab)
    return v, f


def main():
    teile = collections.defaultdict(set)
    with open(PARTS, encoding="utf8") as fh:
        next(fh)
        for line in fh:
            a = line.rstrip("\n").split("\t")
            teile[a[0]].add(a[2])
    namen = list(STOFFE)
    materials = []
    for n in namen:
        hexa, alpha = STOFFE[n]
        m = {
            "name": n,
            "pbrMetallicRoughness": {"baseColorFactor": farbe(hexa, alpha), "metallicFactor": 0.0, "roughnessFactor": 0.8},
            "doubleSided": alpha == 1.0,
        }
        if alpha < 1.0:
            m["alphaMode"] = "BLEND"
        materials.append(m)
    blob = bytearray()
    views, accessors, meshes, nodes = [], [], [], []
    gesamt = 0
    leere = []

    def lege(daten, ziel=None):
        while len(blob) % 4:
            blob.append(0)
        view = {"buffer": 0, "byteOffset": len(blob), "byteLength": len(daten)}
        if ziel:
            view["target"] = ziel
        blob.extend(daten)
        views.append(view)
        return len(views) - 1

    for name, quellen, stoff, ziel, schnitt in TEILE:
        fjs = set()
        for q in quellen:
            fjs |= teile[q] if q.startswith("FMA") else {q}
        stuecke, n = [], 0
        vs, fs = [], []
        for fj in sorted(fjs):  # jedes Element einzeln aufräumen und anteilig vereinfachen
            v, f = aufraeumen(*lies_obj(fj))
            if schnitt is not None:  # grob vorschneiden (10 mm Zugabe), der gerade Schnitt folgt nach dem Vereinfachen
                v, f = aufraeumen(*schneide(v, f, schnitt - 10))
            stuecke.append((v, f))
            n += len(f)
        for v, f in stuecke:
            v, f = aufraeumen(*vereinfache(v, f, max(60, int(ziel * len(f) / n))))
            if schnitt is not None:
                v, f = aufraeumen(*schneide(v, f, schnitt))
            fs.append(f + sum(len(t) for t in vs))
            vs.append(v)
        v, f = np.vstack(vs), np.vstack(fs)
        v = np.stack([v[:, 0], v[:, 2], -v[:, 1]], axis=1) * 0.001  # (x, z, -y) mal 0,001
        nrm = normalen(v, f).astype(np.float32)
        v = v.astype(np.float32)
        klein = len(v) < 65535
        idx = f.astype(np.uint16 if klein else np.uint32).reshape(-1)
        a0 = len(accessors)
        accessors.append({"bufferView": lege(idx.tobytes(), 34963), "componentType": 5123 if klein else 5125, "count": int(idx.size), "type": "SCALAR"})
        accessors.append({"bufferView": lege(v.tobytes(), 34962), "componentType": 5126, "count": len(v), "type": "VEC3", "min": [float(t) for t in v.min(0)], "max": [float(t) for t in v.max(0)]})
        accessors.append({"bufferView": lege(nrm.tobytes(), 34962), "componentType": 5126, "count": len(v), "type": "VEC3"})
        meshes.append({"name": name, "primitives": [{"attributes": {"POSITION": a0 + 1, "NORMAL": a0 + 2}, "indices": a0, "mode": 4, "material": namen.index(stoff)}]})
        nodes.append({"name": name, "mesh": len(meshes) - 1})
        gesamt += len(f)
        if name in PUNKTE:  # leerer Knoten auf einem Punkt der Klappe, für Marker mit `at:`
            lo, hi = v.min(0), v.max(0)
            fx, fy = PUNKTE[name]
            ziel_punkt = np.array([lo[0] + fx * (hi[0] - lo[0]), lo[1] + fy * (hi[1] - lo[1]), (lo[2] + hi[2]) / 2])
            punkt = v[np.argmin(np.linalg.norm(v - ziel_punkt, axis=1))]
            leere.append({"name": "Punkt_" + name, "translation": [round(float(t), 5) for t in punkt]})
        print(f"{name}: {sorted(fjs)} {n} -> {len(f)} Dreiecke, Grenzen {v.min(0).round(3)} bis {v.max(0).round(3)}")

    nodes.extend(leere)
    print("leere Knoten:", leere)
    while len(blob) % 4:
        blob.append(0)
    gltf = {
        "asset": {"version": "2.0", "generator": "herz_bauen.py (BodyParts3D, DBCLS, CC BY 4.0; Bearbeitung CC BY-SA 4.0)", "copyright": "BodyParts3D, (c) The Database Center for Life Science licensed under CC Attribution 4.0 International; Bearbeitung CC BY-SA 4.0"},
        "scene": 0,
        "scenes": [{"name": "Herz", "nodes": list(range(len(nodes)))}],
        "nodes": nodes,
        "meshes": meshes,
        "materials": materials,
        "accessors": accessors,
        "bufferViews": views,
        "buffers": [{"byteLength": len(blob)}],
    }
    js = json.dumps(gltf, separators=(",", ":")).encode("utf8")
    js += b" " * (-len(js) % 4)
    with open(OUT, "wb") as fh:
        fh.write(struct.pack("<III", 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(blob)))
        fh.write(struct.pack("<II", len(js), 0x4E4F534A) + js)
        fh.write(struct.pack("<II", len(blob), 0x004E4942) + bytes(blob))
    print(f"{OUT}: {os.path.getsize(OUT)} Bytes, {gesamt} Dreiecke")


main()
