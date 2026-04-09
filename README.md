<<<<<<< HEAD
# gpu-inference-pipeline-tensorrt
End-to-end ML inference optimization using ONNX Runtime with GPU acceleration and latency benchmarking
=======
# GPU-Accelerated Deep Learning Inference Pipeline

## Overview
This project demonstrates an end-to-end pipeline for optimizing deep learning inference using ONNX Runtime and GPU acceleration.

## Features
- PyTorch model training
- ONNX model export
- ONNX Runtime inference (CPU & GPU)
- Performance benchmarking

## Results
| Runtime | Latency |
|--------|--------|
| CPU ONNX | ~0.026 ms |
| GPU ONNX | ~0.063 ms |

## Key Insights
- GPU introduces overhead for small models
- CPU can outperform GPU for lightweight workloads
- GPU benefits increase with larger models

## Tech Stack
- PyTorch
- ONNX
- ONNX Runtime
- CUDA (via ONNX Runtime GPU)

## How to Run
```bash
pip install -r requirements.txt
python train.py
python onnx_inference.py
python benchmark.py
>>>>>>> 735ed7e (GPU inference pipeline project)
