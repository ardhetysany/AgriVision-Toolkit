# AgriVision Toolkit
Early-stage research utility for comparing YOLO full-image and overlapping fixed-tile inference on agricultural images.

## Quick start
Python 3.10+; install from the repository root:
```bash
pip install -e '.[yolo]'
agrivision image.jpg --weights best.pt --mode both
```
Use your own compatible detection weights and image. Generic pretrained weights do not necessarily recognize agricultural insects. Outputs: annotated JPEGs and JSON with per-class counts, boxes, confidence, tile count and measured inference pipeline latency. Counts are per image, not unique video individuals. NMS can miss duplicates or suppress nearby individuals. No accuracy claims are made without ground truth.

## Google Colab
Upload the project ZIP, unzip it, change directory to the project, install with `!pip install -e '.[yolo]'`, upload an image and compatible weights, then run `!agrivision image.jpg --weights best.pt --mode both`.

## Roadmap
Adaptive tiling, dataset validation, ground-truth evaluation (AP, MAE), video tracking, reproducible benchmarks. These are not implemented yet.

## Tests
`python -m unittest discover -s tests`

## Licensing
Original code is intended for MIT licensing once the owner confirms authorship and copyright notice. Ultralytics has separate AGPL-3.0/commercial licensing terms; review these before distributing an integrated application. No model weights or datasets are included.

## Bahasa Indonesia
Toolkit tahap awal untuk membandingkan inferensi YOLO citra utuh dan fixed tiling. Hasil berupa gambar deteksi dan JSON. Gunakan bobot model yang sesuai dengan objek penelitian. Adaptive tiling dan evaluasi ground truth masih dalam rencana pengembangan.
