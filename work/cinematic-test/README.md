# cinematic-test (11 Dec 2026)
2.5D "cinema plate" test for the deception-investigations channel. Report: ../../research/20d-cinematic-production.md

Run (from this folder):
```
. .venv/bin/activate            # numpy, opencv-python-headless, onnxruntime (re-create with pip if the venv is lost)
python depth.py stills/*.png    # Depth Anything V2 Small (models/da2s.onnx, Apache-2.0) -> depth/
python parallax.py out/arup_parallax_10s.mp4   # shot list at top of SHOTS; thr= enables 2-layer mode
bash finish.sh                  # procedural sound + titles/labels -> out/arup_parallax_10s_final.mp4
```
Model download: https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx
Timings: bench.jsonl (3.6 fps at 1080p30 incl. finishing). Stills are AI (generate_image, Google, C2PA + SynthID).
