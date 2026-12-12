#!/usr/bin/env python3
"""Baut src/models/lunge.glb aus BodyParts3D (partof_BP3D_4.0_obj_99, CC BY 4.0).

Aufruf (Bibliotheken trimesh-frei: numpy, scipy, scikit-image, fast-simplification):
  python3 -I lunge_bauen.py <pylib> <obj-Ordner> <partof_element_parts.txt> <ziel.glb>

<pylib>      Ordner mit den Paketen (pip install --target <pylib> fast-simplification scipy scikit-image)
<obj-Ordner> entpacktes partof_BP3D_4.0_obj_99 (nur gelesen, nichts daraus wird ausgeführt)

Knoten: Luftroehre (FMA7394), Hauptbronchus_rechts (FMA7395), Hauptbronchus_links (FMA7396),
Bronchialbaum (FMA26661 + FMA26662 ohne die Hauptbronchien), Zwerchfell (FMA13295),
Lunge_rechts (FMA7309), Lunge_links (FMA7310).
Der Datensatz enthält KEINE Oberfläche der Lungenflügel: "right lung"/"left lung" bestehen dort nur aus
Bronchien, Lungenarterien und Lungenvenen. Die Lungenflügel sind deshalb eine berechnete Hülle um diese
Teile (Voxel 2 mm, Schließen mit Kugel, glätten), unten am Zwerchfell abgeschnitten.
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
from scipy import ndimage
from skimage import measure

OBJ, PARTS, OUT = sys.argv[2], sys.argv[3], sys.argv[4]
ZWERCHFELL_AB = 1125.0  # mm, Höhe im Datensatz


def lies_obj(fj):
    v, f = [], []
    with open(os.path.join(OBJ, fj + ".obj"), encoding="utf8", errors="replace") as fh:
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


def punkte(v, f, abstand=1.5):
    """Punkte auf der Oberfläche, etwa alle `abstand` mm."""
    a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
    flaeche = 0.5 * np.linalg.norm(np.cross(b - a, c - a), axis=1)
    n = np.maximum(1, np.ceil(flaeche / (abstand * abstand)).astype(int))
    rng = np.random.default_rng(1)
    wahl = np.repeat(np.arange(len(f)), n)
    r1, r2 = rng.random(len(wahl)), rng.random(len(wahl))
    s = np.sqrt(r1)
    p = (1 - s)[:, None] * a[wahl] + (s * (1 - r2))[:, None] * b[wahl] + (s * r2)[:, None] * c[wahl]
    return np.vstack([v, p])


def kugel_weit(maske, r):
    return ndimage.distance_transform_edt(~maske) <= r


def kugel_eng(maske, r):
    return ndimage.distance_transform_edt(maske) > r


def huelle(pts, zwerchfell_pts, seite, vox=2.0, schliessen=55.0, rand=9.0):
    """Hülle um die Punkte einer Lunge (mm), unten am Zwerchfell abgeschnitten."""
    pad = schliessen + rand + 12
    lo = pts.min(0) - pad
    form = np.ceil((pts.max(0) + pad - lo) / vox).astype(int) + 1
    belegt = np.zeros(form, dtype=bool)
    ijk = np.floor((pts - lo) / vox).astype(int)
    belegt[ijk[:, 0], ijk[:, 1], ijk[:, 2]] = True
    voll = kugel_eng(kugel_weit(belegt, schliessen / vox), schliessen / vox)  # Schließen
    voll = kugel_weit(voll, rand / vox)
    # nichts unter der Oberseite des Zwerchfells (je Säule x, y)
    dj = np.floor((zwerchfell_pts - lo) / vox).astype(int)
    ok = np.all((dj[:, :2] >= 0) & (dj[:, :2] < form[:2]), axis=1)
    dj = dj[ok]
    oben = np.full(form[:2], -1, dtype=int)
    np.maximum.at(oben, (dj[:, 0], dj[:, 1]), dj[:, 2])
    # Lücken der Kuppel-Karte füllen (größter Wert der Umgebung)
    oben = ndimage.grey_dilation(oben, size=(5, 5))
    z = np.arange(form[2])[None, None, :]
    voll &= z > (oben[:, :, None] + 1)
    # jede Lunge bleibt auf ihrer Körperseite (x < 0 ist die rechte Seite des Körpers)
    x = lo[0] + (np.arange(form[0]) + 0.5) * vox
    voll &= ((x < -4) if seite == "rechts" else (x > 4))[:, None, None]
    # größtes Stück, glätten
    marken, n = ndimage.label(voll)
    if n > 1:
        groesse = ndimage.sum(voll, marken, range(1, n + 1))
        voll = marken == (1 + int(np.argmax(groesse)))
    feld = ndimage.gaussian_filter(voll.astype(np.float32), 2.5)
    v, f, _, _ = measure.marching_cubes(feld, 0.5)
    return v * vox + lo, f.astype(np.int64)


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


def main():
    teile = collections.defaultdict(set)
    with open(PARTS, encoding="utf8") as fh:
        next(fh)
        for line in fh:
            a = line.rstrip("\n").split("\t")
            teile[a[0]].add(a[2])
    haupt_r, haupt_l = teile["FMA7395"], teile["FMA7396"]
    baum = (teile["FMA26661"] | teile["FMA26662"]) - haupt_r - haupt_l

    roh = {
        "Luftroehre": (fuege(teile["FMA7394"]), 3000),
        "Hauptbronchus_rechts": (fuege(haupt_r), 1800),
        "Hauptbronchus_links": (fuege(haupt_l), 1800),
        "Bronchialbaum": (fuege(baum), 26000),
        "Zwerchfell": (fuege(teile["FMA13295"]), 6000),
    }
    zw_pts = punkte(*roh["Zwerchfell"][0], abstand=1.5)
    # Zwerchfell: nur die Kuppel, die langen Schenkel und der tiefe Rand unten weg (unter ZWERCHFELL_AB)
    zv, zf = roh["Zwerchfell"][0]
    zf = zf[(zv[zf][:, :, 2] >= ZWERCHFELL_AB).any(axis=1)]
    zv = zv.copy()
    zv[:, 2] = np.maximum(zv[:, 2], ZWERCHFELL_AB)  # gerader Schnittrand
    roh["Zwerchfell"] = ((zv, zf), 6000)
    fertig = {}
    for name, ((v, f), ziel) in roh.items():
        v, f = aufraeumen(v, f)
        v, f = vereinfache(v, f, ziel)
        fertig[name] = aufraeumen(v, f)
    for name, fma, seite in (("Lunge_rechts", "FMA7309", "rechts"), ("Lunge_links", "FMA7310", "links")):
        v, f = fuege(teile[fma])
        hv, hf = huelle(punkte(v, f), zw_pts, seite)
        hv, hf = vereinfache(hv, hf, 5000)
        hv, hf = aufraeumen(hv, hf)
        hv = glaetten(hv, hf)
        if volumen(hv, hf) < 0:
            hf = hf[:, ::-1]
        fertig[name] = (hv, hf)

    stoffe = {
        "Atemweg": {"c": farbe("#9fb6c8"), "ds": True},
        "Bronchialbaum": {"c": farbe("#5f86a8"), "ds": True},
        "Zwerchfell": {"c": farbe("#a4523a"), "ds": True},
        "Lunge": {"c": farbe("#e8a0a8", 0.45), "ds": False, "blend": True},
    }
    stoff_von = {
        "Luftroehre": "Atemweg",
        "Hauptbronchus_rechts": "Atemweg",
        "Hauptbronchus_links": "Atemweg",
        "Bronchialbaum": "Bronchialbaum",
        "Zwerchfell": "Zwerchfell",
        "Lunge_rechts": "Lunge",
        "Lunge_links": "Lunge",
    }
    namen = list(stoffe)
    materials = []
    for n in namen:
        s = stoffe[n]
        m = {
            "name": n,
            "pbrMetallicRoughness": {"baseColorFactor": s["c"], "metallicFactor": 0.0, "roughnessFactor": 0.8},
            "doubleSided": s["ds"],
        }
        if s.get("blend"):
            m["alphaMode"] = "BLEND"
        materials.append(m)

    reihen = ["Luftroehre", "Hauptbronchus_rechts", "Hauptbronchus_links", "Bronchialbaum", "Zwerchfell", "Lunge_rechts", "Lunge_links"]
    blob = bytearray()
    views, accessors, meshes, nodes = [], [], [], []
    gesamt = 0

    def lege(daten, ziel=None):
        while len(blob) % 4:
            blob.append(0)
        view = {"buffer": 0, "byteOffset": len(blob), "byteLength": len(daten)}
        if ziel:
            view["target"] = ziel
        blob.extend(daten)
        views.append(view)
        return len(views) - 1

    for name in reihen:
        v, f = fertig[name]
        v = np.stack([v[:, 0], v[:, 2], -v[:, 1]], axis=1) * 0.001  # (x, z, -y) mal 0,001
        nrm = normalen(v, f).astype(np.float32)
        v = v.astype(np.float32)
        klein = len(v) < 65535
        idx = f.astype(np.uint16 if klein else np.uint32).reshape(-1)
        a0 = len(accessors)
        accessors.append({"bufferView": lege(idx.tobytes(), 34963), "componentType": 5123 if klein else 5125, "count": int(idx.size), "type": "SCALAR"})
        accessors.append({"bufferView": lege(v.tobytes(), 34962), "componentType": 5126, "count": len(v), "type": "VEC3", "min": [float(t) for t in v.min(0)], "max": [float(t) for t in v.max(0)]})
        accessors.append({"bufferView": lege(nrm.tobytes(), 34962), "componentType": 5126, "count": len(v), "type": "VEC3"})
        meshes.append({"name": name, "primitives": [{"attributes": {"POSITION": a0 + 1, "NORMAL": a0 + 2}, "indices": a0, "mode": 4, "material": namen.index(stoff_von[name])}]})
        nodes.append({"name": name, "mesh": len(meshes) - 1})
        gesamt += len(f)
        print(f"{name}: {len(f)} Dreiecke, {len(v)} Punkte, Grenzen {v.min(0).round(3)} bis {v.max(0).round(3)}")

    while len(blob) % 4:
        blob.append(0)
    gltf = {
        "asset": {"version": "2.0", "generator": "lunge_bauen.py (BodyParts3D, DBCLS, CC BY 4.0; Bearbeitung CC BY-SA 4.0)", "copyright": "BodyParts3D, (c) The Database Center for Life Science licensed under CC Attribution 4.0 International; Bearbeitung CC BY-SA 4.0"},
        "scene": 0,
        "scenes": [{"name": "Lunge", "nodes": list(range(len(nodes)))}],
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
