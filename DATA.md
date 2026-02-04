# Dataset Notes

Source: Roboflow export (see `Dataset/README.dataset.txt`).

Structure expected by `Dataset/data.yaml`:

- `Dataset/train/images` and `Dataset/train/labels`
- `Dataset/valid/images` and `Dataset/valid/labels`
- `Dataset/test/images` and `Dataset/test/labels`

Classes: `With Helmet`, `Without Helmet` (defined in `Dataset/data.yaml`).

If you need to recreate the dataset from Pascal VOC XML annotations (found in `helmetimages/annotations`), run a small converter script (not included) or use Roboflow export tools.
