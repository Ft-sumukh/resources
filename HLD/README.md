# Track 3: High-Level System Design (HLD) — Roadmap

Focus: **Distributed Systems, Scalability & Architecture** | Total: **16 Sequential Lessons**

## Phase Breakdown

1. **Phase 1 — Traffic, Edge & Scaling Basics (Lessons 1–4):** Networking lifecycle, scalability estimation, load balancing/gateways, caching & CDNs.
2. **Phase 2 — Data Layer at Scale (Lessons 5–8):** Relational DB internals, replication & sharding, consistent hashing, NoSQL trade-offs.
3. **Phase 3 — Distributed Systems & Reliability (Lessons 9–11):** CAP/PACELC, Raft consensus, message queues & async processing, resilience patterns.
4. **Phase 4 — Full-Scale System Design Case Studies (Lessons 12–16):** 5 end-to-end distributed architecture interviews.

## Complete Lesson Roadmap

| # | Phase | Topic | Status | Notes |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Edge & Scaling | Networking & Request Lifecycle (DNS, TCP/IP, HTTP/2 & HTTP/3, TLS, WebSockets, gRPC) | In Progress | [Lesson 1](lesson-01-networking-request-lifecycle.md) |
| 2 | Edge & Scaling | Scalability Fundamentals (Vertical vs. Horizontal Scaling, Statelessness, Latency vs. Throughput, Back-of-the-Envelope Estimation) | Pending | — |
| 3 | Edge & Scaling | Load Balancing (L4 vs. L7, Algorithms, Health Checks) & Reverse Proxies / API Gateways | Pending | — |
| 4 | Edge & Scaling | Caching Strategies (Cache-Aside, Write-Through, Write-Back, Eviction Policies, Cache Stampede) & CDNs | Pending | — |
| 5 | Data at Scale | Relational Databases at Scale (ACID, Indexing B-Trees/LSM, Query Optimization, Connection Pooling) | Pending | — |
| 6 | Data at Scale | Database Scaling — Replication (Leader-Follower, Multi-Leader), Sharding Strategies & Hot Partitions | Pending | — |
| 7 | Data at Scale | Consistent Hashing & Distributed Key-Value Stores | Pending | — |
| 8 | Data at Scale | NoSQL Databases (Document, Wide-Column, Key-Value, Graph) & SQL vs. NoSQL Trade-offs | Pending | — |
| 9 | Distributed & Reliability | Distributed Theory — CAP Theorem, PACELC, Strong vs. Eventual Consistency & Consensus Basics (Raft) | Pending | — |
| 10 | Distributed & Reliability | Asynchronous Processing — Message Queues (Kafka vs. RabbitMQ), Pub/Sub, Dead Letter Queues & Idempotency | Pending | — |
| 11 | Distributed & Reliability | Reliability & Resilience Patterns (Rate Limiting, Circuit Breakers, Retries with Exponential Backoff, Bulkheads) | Pending | — |
| 12 | Case Studies | Case Study 1: URL Shortener & Pastebin (Key generation, read-heavy caching, DB partitioning) | Pending | — |
| 13 | Case Studies | Case Study 2: Real-Time Chat System — WhatsApp/Discord (WebSockets, presence, message ordering) | Pending | — |
| 14 | Case Studies | Case Study 3: News Feed & Social Timeline (Fan-out on write vs. read, hybrid celebrity model) | Pending | — |
| 15 | Case Studies | Case Study 4: Distributed Web Crawler & Search Autocomplete (Trie sharding, politeness, deduplication) | Pending | — |
| 16 | Case Studies | Case Study 5: Video Streaming / Ride-Hailing System — YouTube or Uber (Chunking/CDN or Geospatial QuadTree/Geohash) | Pending | — |
