import argparse
import os
from ultralytics import YOLO
import cv2


def parse_args():
    p = argparse.ArgumentParser(description="Run YOLOv8 inference on image/video")
    p.add_argument("--model", required=True, help="Path to model .pt file")
    p.add_argument("--source", required=True, help="Image or video path")
    p.add_argument("--conf", type=float, default=0.25, help="Confidence threshold")
    p.add_argument("--save", action="store_true", help="Save output frames/video to out.*")
    return p.parse_args()


def main():
    args = parse_args()

    if not os.path.exists(args.model):
        raise FileNotFoundError(f"Model not found: {args.model}")
    if not os.path.exists(args.source):
        raise FileNotFoundError(f"Source not found: {args.source}")

    model = YOLO(args.model)

    # Single predict call handles both images and video paths
    results = model.predict(source=args.source, conf=args.conf, save=args.save)

    print("Done. Check results directory or console output for detections.")


if __name__ == "__main__":
    main()
