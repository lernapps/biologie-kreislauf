#!/usr/bin/env python3
"""Baut src/models/lunge-z.glb aus Z-Anatomy (Startup.blend aus Z-Anatomy.zip, CC BY-SA 4.0).

Schritt 1 (liest die .blend mit dem pip-Paket bpy, Skripte der Datei bleiben aus):
  python3 -I lunge_z_auslesen.py <bpy-Ordner> <Startup.blend> <teile.npz>
Schritt 2:
  python3 -I lunge_z_bauen.py <pylib> <teile.npz> <ziel.glb> [gross]   (pylib: numpy, fast-simplification)
Ohne "gross": Fassung für die App (src/models/lunge.glb, etwa 25 000 Dreiecke; gespart wird zuerst an den
Lappen und am Zwerchfell, der Bronchialbaum behält die meisten Dreiecke). Mit "gross": die erste Fassung
(.vibe/research/lunge-z/lunge-z.glb, etwa 67 000 Dreiecke).

Knoten: Luftroehre ("Trachea"), Hauptbronchus_rechts ("Right main bronchus"), Hauptbronchus_links
("Left main bronchus"), Bronchialbaum (alle übrigen Kurven der Sammlung "Bronchi": Zwischen-, Lappen- und
Segmentbronchien), Lunge_rechts (Superior + Middle + Inferior lobe of right lung), Lunge_links (Superior +
Inferior lobe of left lung), Zwerchfell ("Diaphragm", nur die Kuppel, unten abgeschnitten).
Achsen: Blender (x, y, z) -> glTF (x, z, -y), Meter, y oben, vorn = +z.
"""
import sys

sys.path.insert(0, sys.argv[1])
import json
import os
import struct

import numpy as np
import fast_simplification

NPZ, OUT = sys.argv[2], sys.argv[3]
ZWERCHFELL_AB = 1.135  # m, Höhe im Datensatz
GROSS = len(sys.argv) > 4 and sys.argv[4] == "gross"
# Dreiecke je Teil: (App, gross); Lappen je Lappen
ZIEL = {
    "Luftroehre": (1600, 3500),
    "Hauptbronchus_rechts": (288, 600),
    "Hauptbronchus_links": (400, 600),
    "Bronchialbaum": (16000, 30000),
    "Zwerchfell": (1500, 7000),
    "Lappen_rechts": (1100, 4500),
    "Lappen_links": (1300, 6000),
}
ZIEL = {k: v[1 if GROSS else 0] for k, v in ZIEL.items()}


def aufraeumen(v, f):
    _, erster, rueck = np.unique(np.round(v, 5), axis=0, return_index=True, return_inverse=True)
    v, f = v[erster], rueck.reshape(-1)[f]
    f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])]
    benutzt = np.unique(f)
    neu = np.full(len(v), -1)
    neu[benutzt] = np.arange(len(benutzt))
    return v[benutzt], neu[f]


def vereinfache(v, f, ziel):
    if len(f) <= ziel:
        return v, f
    v2, f2 = fast_simplification.simplify(v.astype(np.float32), f.astype(np.int32), target_count=ziel, agg=5)
    return v2.astype(np.float64), f2.astype(np.int64)


def normalen(v, f):
    fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
    n = np.zeros_like(v)
    for k in range(3):
        np.add.at(n, f[:, k], fn)
    laenge = np.linalg.norm(n, axis=1)
    n[laenge == 0] = [0, 1, 0]
    laenge[laenge == 0] = 1
    return n / laenge[:, None]


def volumen(v, f):
    a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
    return float(np.einsum("ij,ij->i", a, np.cross(b, c)).sum() / 6)


def farbe(hexa, alpha=1.0):
    return [round((int(hexa[i : i + 2], 16) / 255) ** 2.2, 4) for i in (1, 3, 5)] + [alpha]


def main():
    d = np.load(NPZ)
    namen_alle = sorted({k.split("|")[0] for k in d.files})

    def fuege(namen, je_teil=None):
        vs, fs, n = [], [], 0
        for name in namen:
            v, f = d[name + "|v"].astype(np.float64), d[name + "|f"].astype(np.int64)
            if je_teil:  # jedes Teil einzeln vereinfachen (Lappen bleiben getrennte, geschlossene Flächen)
                v, f = aufraeumen(v, f)
                v, f = aufraeumen(*vereinfache(v, f, je_teil))
            vs.append(v)
            fs.append(f + n)
            n += len(v)
        return np.vstack(vs), np.vstack(fs)

    haupt = ["Right main bronchus", "Left main bronchus"]
    lappen_r = ["Superior lobe of right lung", "Middle lobe of right lung", "Inferior lobe of right lung"]
    lappen_l = ["Superior lobe of left lung", "Inferior lobe of left lung"]
    baum = [n for n in namen_alle if "bronchus" in n.lower() and n not in haupt]
    print("Bronchialbaum aus", len(baum), "Kurven:", "; ".join(baum))
    for n in lappen_r + lappen_l:
        print(n, "Volumen (Liter)", round(abs(volumen(d[n + "|v"].astype(np.float64), d[n + "|f"])) * 1000, 3))

    zv, zf = d["Diaphragm|v"].astype(np.float64), d["Diaphragm|f"].astype(np.int64)
    zf = zf[(zv[zf][:, :, 2] >= ZWERCHFELL_AB).any(axis=1)]
    zv = zv.copy()
    zv[:, 2] = np.maximum(zv[:, 2], ZWERCHFELL_AB)

    fertig = {}
    for name, (v, f), ziel in (
        ("Luftroehre", fuege(["Trachea"]), ZIEL["Luftroehre"]),
        ("Hauptbronchus_rechts", fuege(["Right main bronchus"]), ZIEL["Hauptbronchus_rechts"]),
        ("Hauptbronchus_links", fuege(["Left main bronchus"]), ZIEL["Hauptbronchus_links"]),
        ("Bronchialbaum", fuege(baum), ZIEL["Bronchialbaum"]),
        ("Zwerchfell", (zv, zf), ZIEL["Zwerchfell"]),
    ):
        v, f = aufraeumen(v, f)
        v, f = aufraeumen(*vereinfache(v, f, ziel))
        if name != "Zwerchfell" and volumen(v, f) < 0:  # Röhren: Flächen nach außen drehen
            f = f[:, ::-1]
        fertig[name] = (v, f)
    fertig["Lunge_rechts"] = fuege(lappen_r, ZIEL["Lappen_rechts"])
    fertig["Lunge_links"] = fuege(lappen_l, ZIEL["Lappen_links"])

    stoffe = {
        "Atemweg": {"c": farbe("#9fb6c8"), "ds": True},
        "Bronchialbaum": {"c": farbe("#5f86a8"), "ds": True},
        "Zwerchfell": {"c": farbe("#a4523a"), "ds": True},
        "Lunge": {"c": farbe("#e8a0a8", 0.45), "ds": False, "blend": True},
    }
    stoff_von = {"Luftroehre": "Atemweg", "Hauptbronchus_rechts": "Atemweg", "Hauptbronchus_links": "Atemweg", "Bronchialbaum": "Bronchialbaum", "Zwerchfell": "Zwerchfell", "Lunge_rechts": "Lunge", "Lunge_links": "Lunge"}
    namen = list(stoffe)
    materials = []
    for n in namen:
        s = stoffe[n]
        m = {"name": n, "pbrMetallicRoughness": {"baseColorFactor": s["c"], "metallicFactor": 0.0, "roughnessFactor": 0.8}, "doubleSided": s["ds"]}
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
        v = np.stack([v[:, 0], v[:, 2], -v[:, 1]], axis=1)  # (x, z, -y)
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
        print(f"{name}: {len(f)} Dreiecke, {len(v)} Punkte, Volumen {volumen(v.astype(np.float64), f) * 1000:.3f} l, Grenzen {v.min(0).round(3)} bis {v.max(0).round(3)}")

    while len(blob) % 4:
        blob.append(0)
    recht = "Z-Anatomy (z-anatomy.com, CC BY-SA 4.0), darin BodyParts3D, (c) The Database Center for Life Science; Bearbeitung CC BY-SA 4.0"
    gltf = {
        "asset": {"version": "2.0", "generator": "lunge_z_bauen.py", "copyright": recht},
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
