#!/usr/bin/env python3
"""Verkleinert ein PNG mit Transparenz auf die Breite <breite> (Pillow, Lanczos), ohne die Farben zu verringern.
Aufruf: python3 -I poster_verkleinern.py <bild.png> <breite>"""
import os
import sys

from PIL import Image

p, breite = sys.argv[1], int(sys.argv[2])
vorher = os.path.getsize(p)
bild = Image.open(p).convert("RGBA")
bild = bild.resize((breite, round(bild.height * breite / bild.width)), Image.Resampling.LANCZOS)
bild.save(p, optimize=True)
print(p, vorher, "->", os.path.getsize(p), "Bytes", bild.size)
