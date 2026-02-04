# Helmet Detection (YOLOv8)

Small project for helmet detection using YOLOv8 (Ultralytics). This repository contains training configs, notebooks and small utilities to run inference on images/videos.

## What’s included
- `Dataset/` — dataset folders (not tracked by git by default)
- `notebooks/` — training & inference notebooks (kept for reference)
- `runs/` — training outputs (ignored by default)
- `scripts/` — small utilities for inference/training

## Quickstart
1. Create a Python environment (recommended: venv or conda).
2. Install dependencies (see `requirements.txt`). Note: install `torch` separately for the correct CUDA/CPU build.

```bash
python -m pip install -r requirements.txt
# Example (CPU-only PyTorch):
# pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

Run inference on an image or video (example):

```bash
python scripts/infer.py --model runs/detect/helmet-detect/weights/best.pt --source data/sample.jpg --conf 0.25
```

Train with Ultralytics CLI (example):

```bash
python -m ultralytics train data=Dataset/data.yaml model=yolov8n.pt epochs=20 imgsz=640 batch=8 name=helmet-detect
```

## Model weights & large files
Do NOT commit large model weights or the full dataset into this repo. Options:

- Use Git LFS for `.pt` files (see `.gitattributes`).
- Publish model weights as a GitHub Release and include a download link here.

## Dataset
Dataset originates from Roboflow (export metadata included under `Dataset/`). See `DATA.md` for details and reproduction steps.

## Contributing
Small changes welcome. Open issues or pull requests for bug fixes and improvements.

## License
This project is licensed under the MIT License — see `LICENSE`.
