# 🐳 Docker & Containerization

> **"Containers guarantee that software executes predictably across development laptops, CI pipelines, and production clusters."**

---

## 📖 Reference Guides & Tutorials
- **[Docker Official Documentation](https://docs.docker.com)**: Engine, Compose, BuildKit, Multi-platform builds.
- **[Docker Curriculum](https://docker-curriculum.com)**: Beginner-friendly hands-on tutorial with AWS deployment.
- **[Play with Docker Classroom](https://labs.play-with-docker.com)**: Free browser-based Docker terminal environments.

---

## ⚡ Production Dockerfile Best Practices
1. **Multi-Stage Builds**: Compile binaries in heavy builder stages; copy single binary to `scratch` or `alpine` for minimal image size.
2. **Layer Caching**: Order commands from least frequently changed (dependencies) to most frequently changed (source code).
3. **Non-Root Execution**: `USER appuser` to eliminate container escape privilege escalation vulnerabilities.
- Last Verified: `2026-09-01`
