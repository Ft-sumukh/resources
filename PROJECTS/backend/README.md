# ⚙️ High-Throughput Backend Microservices

> **"Design systems handling thousands of requests per second with strict latency SLAs."**

---

## 🛠️ Flagship Blueprint: Distributed High-Concurrency Rate Limiter
- **Algorithms**: Token Bucket & Sliding Window Log in Redis using Lua scripts.
- **Framework**: Go (Gin / Fiber) or Rust (Actix-Web).
- **Benchmarking**: Load tested with `wrk` and `k6` to prove 50,000+ RPS with p99 latency < 5ms.
- Last Verified: `2026-09-01`
