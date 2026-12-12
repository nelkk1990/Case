#!/usr/bin/env python3
"""CPU upscaler for stills (onnxruntime, tiled). Default: realesr-general-x4v3 (chosen 12 Dec 2026 after a clean benchmark:
~28 s/still vs x2plus ~107 s and x4plus ~422 s at 2 threads, detail close to x4plus, keeps screen/fabric texture x2plus smooths away),
then INTER_AREA to the target size.
usage:
  python upscale.py IN.png [IN2.png ...] [--model x4v3|x2plus|x4plus|lanczos] [--width 1920 --height 1080]  (cover + centre-crop) [--out DIR] [--tile 256]
  (run with ../../cinematic-test/.venv/bin/python, which has onnxruntime + opencv)
Models (BSD-3, official weights converted by export_onnx.py): models/RealESRGAN_x2plus.onnx,
models/realesr-general-x4v3.onnx, models/RealESRGAN_x4plus.onnx
"""
import sys, os, time, json, argparse
import numpy as np, cv2, onnxruntime as ort
HERE = os.path.dirname(os.path.abspath(__file__))
MODELS = {"x2plus": ("RealESRGAN_x2plus.onnx", 2), "x4v3": ("realesr-general-x4v3.onnx", 4), "x4plus": ("RealESRGAN_x4plus.onnx", 4)}

def run_tiled(sess, img, scale, tile, pad=12):
    h, w, _ = img.shape
    x = img[:, :, ::-1].astype(np.float32) / 255.0          # BGR->RGB
    out = np.zeros((h * scale, w * scale, 3), np.float32)
    for y0 in range(0, h, tile):
        for x0 in range(0, w, tile):
            y1, x1 = min(y0 + tile, h), min(x0 + tile, w)
            ya, xa = max(y0 - pad, 0), max(x0 - pad, 0)
            yb, xb = min(y1 + pad, h), min(x1 + pad, w)
            # x2plus pixel-unshuffles: input sides must be even
            if (yb - ya) % 2: yb = yb - 1 if yb == h else yb + 1
            if (xb - xa) % 2: xb = xb - 1 if xb == w else xb + 1
            patch = x[ya:yb, xa:xb].transpose(2, 0, 1)[None]
            res = sess.run(None, {"in": np.ascontiguousarray(patch)})[0][0].transpose(1, 2, 0)
            oy, ox = (y0 - ya) * scale, (x0 - xa) * scale
            out[y0 * scale:y1 * scale, x0 * scale:x1 * scale] = res[oy:oy + (y1 - y0) * scale, ox:ox + (x1 - x0) * scale]
    return (np.clip(out, 0, 1)[:, :, ::-1] * 255.0 + 0.5).astype(np.uint8)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", nargs="+"); ap.add_argument("--model", default="x4v3")
    ap.add_argument("--width", type=int, default=1920); ap.add_argument("--height", type=int, default=1080); ap.add_argument("--out", default=os.path.join(HERE, "out"))
    ap.add_argument("--tile", type=int, default=256); ap.add_argument("--threads", type=int, default=2)
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    sess = None
    if a.model != "lanczos":
        so = ort.SessionOptions(); so.intra_op_num_threads = a.threads
        sess = ort.InferenceSession(os.path.join(HERE, "models", MODELS[a.model][0]), so, providers=["CPUExecutionProvider"])
    for p in a.inputs:
        img = cv2.imread(p, cv2.IMREAD_COLOR); t0 = time.time()
        h, w = img.shape[:2]; W, H = a.width, a.height
        k = max(W / w, H / h); sw, sh = max(W, round(w * k)), max(H, round(h * k))   # cover, then centre-crop
        if sess is None:
            big = cv2.resize(img, (sw, sh), interpolation=cv2.INTER_LANCZOS4)
        else:
            sr = run_tiled(sess, img, MODELS[a.model][1], a.tile)
            big = cv2.resize(sr, (sw, sh), interpolation=cv2.INTER_AREA)
        y0, x0 = (sh - H) // 2, (sw - W) // 2; big = big[y0:y0 + H, x0:x0 + W]
        dt = time.time() - t0
        o = os.path.join(a.out, f"{os.path.splitext(os.path.basename(p))[0]}_{a.model}_{W}.png")
        cv2.imwrite(o, big)
        rec = dict(file=o, model=a.model, src=f"{w}x{h}", dst=f"{W}x{H}", seconds=round(dt, 1), threads=a.threads, tile=a.tile)
        print(json.dumps(rec)); open(os.path.join(HERE, "bench.jsonl"), "a").write(json.dumps(rec) + "\n")

if __name__ == "__main__":
    main()
