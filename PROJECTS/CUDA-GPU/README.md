# ⚡ CUDA & GPU Kernel Optimization Projects

> **"Bypass framework overhead by writing high-performance CUDA C++ kernels."**

---

## 🛠️ Flagship Blueprint: Custom GEMM Kernel Optimizer
- **Language**: CUDA C++, C++17.
- **Implementations**:
  1. Naive global memory GEMM.
  2. 2D Shared Memory Tiling + Bank Conflict Resolution.
  3. Register Tiling & Vectorized Memory Access (`float4`).
  4. Tensor Core acceleration using WMMA / CUTLASS.
- **Benchmarking**: Performance comparison plot against `cuBLAS` showing >85% hardware theoretical peak TFLOPS.
- Last Verified: `2026-09-01`
