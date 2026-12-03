#!/usr/bin/env python3
"""make.fun entry: Teacup Kitten at Sunrise (u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115).

Deterministic, no network: copies the image this repository holds
(kitten.png) to the grader output directory as entry.png.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kitten.png")
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)
DEST = os.path.join(OUT, "entry.png")
with open(SRC, "rb") as f:
    data = f.read()
with open(DEST, "wb") as f:
    f.write(data)
os.chmod(DEST, 0o644)
print("Wrote " + DEST + " (" + str(len(data)) + " bytes)")
