# HLD Lesson 1: Networking & Request Lifecycle

**Status:** Active | **Focus:** DNS, TCP/IP, TLS 1.3, HTTP/1.1 vs. HTTP/2 vs. HTTP/3, WebSockets, gRPC

---

## 1. End-to-End Request Lifecycle

When a user enters `https://api.example.com/feed`, the request traverses:

1. **DNS Resolution:** Browser cache $\to$ OS cache (`/etc/hosts`) $\to$ Recursive Resolver (ISP / `1.1.1.1`) $\to$ Root NS $\to$ TLD NS (`.com`) $\to$ Authoritative NS $\to$ Returns A/AAAA IP with a **TTL**.
2. **TCP Handshake (1 RTT):** `SYN` $\to$ `SYN-ACK` $\to$ `ACK`. Establishes reliable, ordered byte-stream delivery and congestion control window (`cwnd`).
3. **TLS Handshake:**
   - **TLS 1.2:** 2 RTTs on fresh connection.
   - **TLS 1.3:** 1 RTT on fresh connection (keys exchanged in initial ClientHello/ServerHello); **0-RTT resumption** possible for repeat clients, but vulnerable to **replay attacks** (only safe for strictly idempotent reads).
4. **Application Protocol Exchange:** Client sends HTTP/1.1, HTTP/2, or HTTP/3 request; upgrades to WebSockets if bidirectional streaming is needed.

---

## 2. Application Protocol Comparison

| Protocol | Transport | Multiplexing | Head-of-Line (HoL) Blocking | Best Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **HTTP/1.1** | TCP | No (1 request per active TCP conn; browsers open ~6 conns) | **Application + Transport HoL** | Simple legacy REST, static compatibility |
| **HTTP/2** | TCP | Yes (multiple streams over 1 TCP connection) | **Transport-level TCP HoL** (1 lost packet stalls all streams) | Modern web APIs, **gRPC** transport |
| **HTTP/3 (QUIC)** | UDP | Yes (independent QUIC streams) | **No cross-stream HoL** (packet loss affects only that stream) | Mobile/flaky networks, connection migration (Wi-Fi $\to$ 5G) |
| **WebSockets** | TCP | Frame-based full-duplex | Transport TCP HoL | Real-time chat, live tickers, collaborative editors |
| **gRPC** | HTTP/2 | Yes + bidirectional streaming | Transport TCP HoL | Internal microservice-to-microservice RPC (Protobuf) |

---

## 3. Core Trade-offs to Analyze

### 1. gRPC vs. REST / JSON
- **gRPC:** Binary Protobuf payloads (smaller, faster serialization), strict `.proto` schema contracts, native streaming. Downside: limited direct browser support (needs gRPC-Web proxy), harder to inspect with plain `curl`.
- **REST/JSON:** Universal browser/tooling support, human-readable, cache-friendly via standard HTTP verbs/CDNs. Downside: verbose payloads, weaker compile-time contracts unless OpenAPI is enforced.

### 2. Short vs. Long DNS TTL
- **Short TTL (e.g., 30s–60s):** Fast traffic shifting during regional outages or blue-green cutovers. Trade-off: higher DNS lookup latency for cold clients and increased load on authoritative nameservers.
- **Long TTL (e.g., 3600s+):** Maximum edge/client caching and lowest lookup latency. Trade-off: slow failover when an origin IP dies (stale caches persist until TTL expires).

### 3. Stateful Persistent Connections (WebSockets) vs. Stateless HTTP
- **WebSockets:** Eliminates repeated HTTP headers and handshake overhead for frequent bidirectional updates. Trade-off: servers become stateful (file descriptors, memory per open socket, sticky load balancing, graceful drain complexity on deploys).

---

## 4. Real-World System Scenario

**Scenario:** A **Live Collaborative Editor / Financial Ticker Dashboard** serving global mobile users on unstable cellular networks.
- **Initial Shell & Static Assets:** Served over **HTTP/3 (QUIC) + TLS 1.3** so packet loss on a single asset stream does not stall other assets, and switching from Wi-Fi to 5G preserves the QUIC Connection ID without re-handshaking.
- **Real-Time Live Feed / Cursor Sync:** Upgraded to **WebSockets** (with SSE or long-polling fallback behind restrictive corporate proxies) to push sub-second updates without polling overhead.
- **Internal Backend Pricing & Auth Services:** Communicate via **gRPC over HTTP/2** using persistent connection pools and Protobuf schemas for low-latency, strongly typed internal RPCs.

---

## 5. Mastery Check (Required to Unlock Lesson 2)

1. Why does **HTTP/2** eliminate *application-layer* head-of-line blocking compared to HTTP/1.1, yet still suffer from *transport-layer* head-of-line blocking—and how does **HTTP/3 (QUIC)** solve it?

---

## 6. Notes & Analysis
*(Add your trade-off notes and Mastery Check answer here when ready.)*
