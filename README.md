# Remote GPU Inference Infrastructure

## Overview

A distributed AI inference project connecting a Linux VPS
to a remote NVIDIA GPU server using secure SSH tunneling.

## Architecture

Local Computer
    |
    v
Linux VPS (HTTP Client)
    |
    v
Encrypted SSH Tunnel
    |
    v
Vast.ai GPU Server
    |
    v
Ollama + Qwen 2.5 3B + NVIDIA RTX 5070 Ti

## Technology Stack

- Linux
- Python 3.12
- PyTorch 2.11
- NVIDIA CUDA 12.8
- Vast.ai
- Ollama
- Qwen 2.5 3B
- SSH Tunneling
- REST API

## Hardware Specifications

- GPU: NVIDIA RTX 5070 Ti
- VRAM: 16 GB
- CPU: Intel Core i5-12400F
- RAM: 32 GB

## Benchmark Results

| Metric | Result |
|---|---|
| CPU matrix multiplication | 194.05 ms |
| GPU matrix multiplication | 4.33 ms |
| GPU speedup | 44.84x |
| LLM generation speed | 302.11 tokens/sec |
| API server processing time | 1.49 sec |
| Generated tokens | 445 |
| Model GPU offloading | 100% GPU |

## Benchmark Methodology

Matrix multiplication of two 4000 x 4000 tensors
using PyTorch on CPU and GPU.

The benchmark measures computation time and excludes
CPU-to-GPU data transfer time. Results are from an
initial test rather than repeated statistical trials.

## Project Objectives

- Provision remote GPU infrastructure.
- Configure CUDA and PyTorch.
- Compare CPU and GPU performance.
- Deploy a large language model.
- Benchmark LLM inference performance.
- Establish secure remote API connectivity.

## Future Improvements

- Python inference client
- Persistent SSH tunneling
- Automated GPU provisioning
- Prometheus and Grafana monitoring
- RAG application integration

## Project Status

Proof of concept completed.
Production automation is planned.

## Author

Erkin Ozkan

