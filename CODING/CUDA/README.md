# ⚡ CUDA C/C++ & GPU Hardware Acceleration

> **"Writing custom CUDA kernels unlocks 100x speedups for deep learning operators, physical simulations, and quantitative finance models."**

---

## 📖 Canonical NVIDIA Resources & Documentation
- **[NVIDIA CUDA C/C++ Programming Guide](https://docs.nvidia.com/cuda/cuda-c-programming-guide/index.html)**: The official manual on the SIMT execution model, thread blocks, grids, and memory spaces.
- **[NVIDIA Deep Learning Institute (DLI)](https://www.nvidia.com/en-us/training/)**: Hands-on GPU-accelerated computing courses.
- **CUDA by Example** - Jason Sanders & Edward Kandrot.

---

## 🎯 GPU Hardware Architecture Concepts
- **Grid $\to$ Thread Block $\to$ Warp (32 Threads)**.
- **Memory Hierarchy**: Registers $\to$ Shared Memory ($L1$ cache latency, bank conflicts) $\to$ $L2$ Cache $\to$ Global GPU Memory (GDDR6 / HBM3).
- **Optimization Patterns**: Coalesced global memory access, shared memory tiling for matrix multiplication (GEMM), avoiding warp divergence, utilizing Tensor Cores via WMMA/CUTLASS.
- Last Verified: `2026-09-01`
