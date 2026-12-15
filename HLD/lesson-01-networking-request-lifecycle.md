# HLD Lesson 1: Networking & Request Lifecycle

**Status:** Active

## Core Architectural Concepts
- **End-to-End Request Lifecycle:** DNS resolution (browser/OS/recursive resolver/root/TLD/authoritative NS, TTL) $\to$ TCP 3-way handshake (SYN, SYN-ACK, ACK — 1 RTT) $\to$ TLS 1.3 handshake (1 RTT vs. TLS 1.2's 2 RTT; 0-RTT replay risk) $\to$ Application layer.
- **Application Protocols:**
  - **HTTP/1.1:** Application-level head-of-line (HoL) blocking; persistent connections/pooling.
  - **HTTP/2:** Stream multiplexing over one TCP connection (eliminates HTTP-level HoL, but retains TCP-level HoL blocking).
  - **HTTP/3 (QUIC):** Runs over UDP with independent stream loss recovery and connection migration.
  - **WebSockets:** Full-duplex persistent connection.
  - **gRPC:** HTTP/2 + Protobuf binary framing.

## Trade-offs to Analyze
- **gRPC vs. REST/JSON:** Internal microservices vs. public browser APIs (contracts, serialization overhead, debugging, browser support).
- **Short vs. Long DNS TTL:** Fast failover vs. resolver latency and DNS load.
- **Stateful Persistent Connections (WebSockets) vs. Stateless HTTP:** Low overhead per message vs. server memory and file descriptor limits.

## Real-World Scenario
**Live Collaborative Editor / Financial Ticker Dashboard** for global mobile users on unstable cellular networks: analyze why initial page load benefits from HTTP/3 + TLS 1.3, live updates use WebSockets (with fallback), and backend pricing services talk over gRPC.

## Mastery Check
- Why does **HTTP/2** eliminate *application-layer* head-of-line blocking compared to HTTP/1.1, yet still suffer from *transport-layer* head-of-line blocking—and how does **HTTP/3 (QUIC)** solve it?

## Your Notes & Analysis
*(Pending completion)*
