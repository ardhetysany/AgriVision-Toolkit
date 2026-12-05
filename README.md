# AgriVision Toolkit

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![YOLO](https://img.shields.io/badge/YOLO-11-green)
![Version](https://img.shields.io/badge/Version-0.1.0-orange)
![Status](https://img.shields.io/badge/Status-Experimental-yellow)

An open-source computer vision toolkit for
agricultural small object detection using
YOLO and image tiling.

## Overview

AgriVision Toolkit aims to provide accessible
computer vision tools for students, researchers,
and developers working in agricultural AI.

## Features

- YOLO11 object detection
- Full image inference (M0)
- Overlapping fixed tiling (M1)
- Experimental adaptive tiling (M2)
- Bounding box merging using NMS
- Object counting by class
- Interactive Gradio dashboard
- CSV benchmark export
- Detection and latency visualization

## Interactive Demo

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ardhetysany/AgriVision-Toolkit/blob/main/AgriVision_Demo.ipynb)

## Method Comparison

![Comparison](docs/method_comparison.png)

## Benchmark Results

| Method | Tiles | Detections | Time (s) |
|---|---:|---:|---:|
| Full Image | 1 | 15 | 0.329 |
| Fixed Tiling | 4 | 64 | 0.851 |
| Adaptive Tiling | 1 | 27 | 0.156 |

Results represent a preliminary single-image
demonstration, not a validated accuracy benchmark.

## Detection Statistics

![Detection](docs/detection_chart.png)

## Processing Time

![Latency](docs/latency_chart.png)

## Limitations

- Uses pretrained YOLO11n weights.
- Agricultural-specific detection requires
  suitable training datasets and model weights.
- Adaptive tiling is currently resolution-based.
- Detection counts do not establish accuracy.
- Ground-truth evaluation is planned.

## Roadmap

- Advanced adaptive tiling
- Dataset validation
- Agricultural model integration
- Ground-truth evaluation
- Video tracking and unique object counting
- Improved API and documentation

## Contributing

Contributions, bug reports, feature requests,
and research collaborations are welcome.

## Acknowledgments

- Ultralytics YOLO
- OpenCV
- Gradio
- Google Colab

## Author

Ardhety Fadhilah Sany

GitHub: https://github.com/ardhetysany
