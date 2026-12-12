"""Monocular depth for 2.5D parallax. Depth Anything V2 Small (Apache-2.0) via onnxruntime, CPU.
usage: python depth.py stills/*.png   -> writes depth/<name>.png (16-bit, 1=near) + timing"""
import sys, time, os, json
import numpy as np, cv2, onnxruntime as ort

os.makedirs("depth", exist_ok=True)
so = ort.SessionOptions(); so.intra_op_num_threads = 2
t0 = time.time()
sess = ort.InferenceSession("models/da2s.onnx", so, providers=["CPUExecutionProvider"])
print("model load", round(time.time() - t0, 2), "s")
inp = sess.get_inputs()[0].name
mean = np.array([0.485, 0.456, 0.406], np.float32); std = np.array([0.229, 0.224, 0.225], np.float32)
log = {}
for p in sys.argv[1:]:
    img = cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB)
    h, w = img.shape[:2]
    H = 518; W = int(round(H * w / h / 14)) * 14
    x = cv2.resize(img, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255
    x = ((x - mean) / std).transpose(2, 0, 1)[None]
    t = time.time()
    d = sess.run(None, {inp: x})[0][0]
    dt = time.time() - t
    d = cv2.resize(d, (w, h), interpolation=cv2.INTER_CUBIC)
    d = (d - d.min()) / (d.max() - d.min() + 1e-6)  # relative inverse depth, 1 = near
    name = os.path.splitext(os.path.basename(p))[0]
    cv2.imwrite(f"depth/{name}.png", (d * 65535).astype(np.uint16))
    cv2.imwrite(f"depth/{name}_viz.jpg", cv2.applyColorMap((d * 255).astype(np.uint8), cv2.COLORMAP_INFERNO))
    log[name] = round(dt, 2); print(name, f"{W}x{H}", round(dt, 2), "s")
json.dump(log, open("depth/timing.json", "w"))
