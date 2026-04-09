# 🚀 GPU-Accelerated Deep Learning Inference Pipeline

## 📌 Overview
This project demonstrates an end-to-end deep learning inference pipeline optimized for performance using ONNX Runtime with CPU and GPU execution.

## ⚡ Key Features
- PyTorch model training (MNIST)
- Model export to ONNX format
- Inference using ONNX Runtime
- CPU vs GPU latency benchmarking
- Performance analysis and system-level insights

## 📊 Benchmark Results

| Runtime | Latency |
|--------|--------|
| CPU ONNX | ~0.026 ms |
| GPU ONNX | ~0.063 ms |

## 🧠 Key Insights
- GPU introduces overhead for small models
- CPU outperforms GPU for lightweight workloads
- GPU becomes beneficial for large-scale models

## 🏗️ Pipeline Architecture
PyTorch → ONNX → ONNX Runtime → CPU/GPU Benchmark

## 🛠️ Tech Stack
- PyTorch
- ONNX
- ONNX Runtime
- CUDA (via GPU execution provider)

## ▶️ How to Run

```bash
pip install -r requirements.txt
python train.py
python onnx_inference.py
python benchmark.py
