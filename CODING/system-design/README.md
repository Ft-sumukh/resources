# 🌐 System Design & Scalable Distributed Architecture

> **"System Design is the art of balancing trade-offs between latency, throughput, availability, consistency, and cost."**

---

## 📖 Essential Reading & Curricula

1. **[System Design Primer (Donne Martin)](https://github.com/donnemartin/system-design-primer)**
   - The #1 open-source roadmap covering caching, load balancers, sharding, indexes, and async message queues.
2. **[Designing Data-Intensive Applications (DDIA)](https://dataintensive.net)**
   - By Martin Kleppmann. Explains B-Trees vs LSM-Trees, replication lag, multi-leader replication, 2PC, Paxos, and Raft.
3. **[ByteByteGo System Design Blog & Book (Alex Xu)](https://bytebytego.com)**
   - Visual diagrams explaining Rate Limiters, URL Shorteners, Notification Systems, YouTube, and Payment Gateways.

---

## 📐 Architecture Cheat Sheet
- **CAP Theorem**: Consistency, Availability, Partition Tolerance (Choose CP or AP in a network partition).
- **PACELC Theorem**: If Partition (P), trade Availability (A) vs Consistency (C); Else (E), trade Latency (L) vs Consistency (C).
- **Caching Strategies**: Cache-Aside, Write-Through, Write-Behind (Write-Back), Refresh-Ahead.
- **Database Scaling**: Read Replicas, Horizontal Sharding (Consistent Hashing), Federation.
- **Communication**: REST, gRPC (Protocol Buffers), WebSockets, Kafka Event Streams.
- Last Verified: `2026-09-01`
