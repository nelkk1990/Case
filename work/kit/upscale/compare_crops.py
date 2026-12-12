#!/usr/bin/env python3
"""Side-by-side 1:1 crops of the benchmark outputs (out/<still>_<model>_1920.png) -> crops/compare_<n>.png
run with ../../cinematic-test/.venv/bin/python"""
import cv2, numpy as np, os, sys
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
MODELS = ["lanczos", "x4v3", "x2plus", "x4plus"]
# (still, crop x, y, w, h) on the 1920x1080 outputs: fine detail that separates the models
CROPS = [("arup_01_wide", 1180, 330, 420, 300), ("arup_01_wide", 1080, 640, 420, 300),
         ("arup_02_screen", None, None, 420, 300), ("arup_03_click", None, None, 420, 300)]
def auto(img, w, h):   # pick the most detailed window (highest Laplacian variance) on a coarse grid
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32); L = np.abs(cv2.Laplacian(g, cv2.CV_32F))
    best = (0, 0, 0)
    for y in range(0, img.shape[0] - h, 60):
        for x in range(0, img.shape[1] - w, 60):
            v = L[y:y + h, x:x + w].mean()
            if v > best[0]: best = (v, x, y)
    return best[1], best[2]
rows = []
for k, (s, x, y, w, h) in enumerate(CROPS):
    ims = {m: cv2.imread(f"out/{s}_{m}_1920.png") for m in MODELS}
    if any(v is None for v in ims.values()): print("missing", s); continue
    if x is None: x, y = auto(ims["lanczos"], w, h)
    tiles = []
    for m in MODELS:
        t = ims[m][y:y + h, x:x + w].copy()
        cv2.putText(t, m, (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2, cv2.LINE_AA)
        tiles.append(t)
    row = np.hstack(tiles); cv2.putText(row, f"{s} @({x},{y})", (8, h - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1, cv2.LINE_AA)
    rows.append(row); cv2.imwrite(f"crops/compare_{k}_{s}.png", row)
cv2.imwrite("crops/compare_all.jpg", np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 92]); print("ok")
